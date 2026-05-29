"""Protect MSSRB account, authentication, and unsupported auth-scope rules."""

import csv
from hashlib import sha256

from test_utils import MSSRBTestCase

from mssrb.boundary.terminal_app import TerminalApp
from mssrb.entity.admin import Admin
from mssrb.entity.enums import Role
from mssrb.entity.student import Student
from mssrb.util.exceptions import AuthenticationError, UnsupportedFeatureError, ValidationError


class AuthTests(MSSRBTestCase):
    """Verify student/admin authentication and registration constraints."""

    def test_seed_student_login_uses_strict_documented_seed_password(self):
        """Ensure seeded student credentials authenticate with the documented password."""
        account = self.login_student1()
        self.assertIsInstance(account, Student)
        self.assertEqual(account.email, "student1@student.monash.edu")

    def test_seed_admin_login_routes_to_admin(self):
        """Ensure seeded admin credentials authenticate as an Admin account."""
        account = self.login_admin()
        self.assertIsInstance(account, Admin)
        self.assertEqual(account.email, "admin@monash.edu")

    def test_invalid_login_rejected(self):
        """Ensure invalid credentials do not authenticate an account."""
        with self.assertRaises(AuthenticationError):
            self.context.auth_controller.login("student1@student.monash.edu", "wrong")

    def test_password_hashes_are_salted_pbkdf2_and_legacy_hashes_upgrade(self):
        """Ensure stored passwords use salted PBKDF2 and old SHA-256 hashes migrate."""
        repository = self.context.auth_controller.auth_service.account_repository
        student1 = repository.find_by_email("student1@student.monash.edu")
        student2 = repository.find_by_email("student2@student.monash.edu")
        self.assertTrue(student1.password_hash.startswith("pbkdf2_sha256$"))
        self.assertTrue(student2.password_hash.startswith("pbkdf2_sha256$"))
        self.assertNotEqual(student1.password_hash, student2.password_hash)

        student1.password_hash = sha256("Student123!".encode("utf-8")).hexdigest()
        repository.save_account(student1)
        self.context.auth_controller.login("student1@student.monash.edu", "Student123!")
        migrated = repository.find_by_email("student1@student.monash.edu")
        self.assertTrue(migrated.password_hash.startswith("pbkdf2_sha256$"))
        self.assertNotEqual(migrated.password_hash, student1.password_hash)

    def test_login_uses_hidden_password_prompt(self):
        """Ensure login reads passwords through the hidden prompt path."""
        app = TerminalApp(self.data_dir)
        called = {"secret": False}

        def choice_or_back(prompt):
            """
            Return the scripted email and fail on unexpected visible prompts.
            """
            if prompt == "Email":
                return "student1@student.monash.edu"
            self.fail(f"Unexpected visible prompt: {prompt}")

        def secret_or_back(prompt):
            """
            Record that the hidden password prompt was used.
            """
            called["secret"] = True
            self.assertEqual(prompt, "Password")
            return "wrong"

        app.renderer.choice_or_back = choice_or_back
        # Replace only the prompt methods so this test checks the login path.
        app.renderer.secret_or_back = secret_or_back
        app.renderer.option = lambda _max_option, _prompt="Choose an option": 2
        app._login()
        self.assertTrue(called["secret"])

    def test_public_demo_reset_requires_admin_credentials(self):
        """Ensure the public reset option cannot be used with student credentials."""
        app = TerminalApp(self.data_dir)
        app.context.auth_controller.register_student(
            "Temp",
            "Student",
            "12345678",
            "temp.student@student.monash.edu",
            "Student123",
            "0499000000",
        )
        choices = iter(["4", "5"])
        app.renderer.choice = lambda _prompt="Choose an option: ": next(choices)
        app.renderer.choice_or_back = lambda prompt: "student1@student.monash.edu" if prompt == "Admin email" else None
        app.renderer.secret_or_back = lambda prompt: "Student123!" if prompt == "Admin password" else None
        app.renderer.pause = lambda: None

        app.run()

        account = app.context.auth_controller.auth_service.account_repository.find_by_email(
            "temp.student@student.monash.edu"
        )
        self.assertIsNotNone(account)

    def test_admin_can_confirm_demo_reset(self):
        """Ensure admins can still reset demo data for marker walkthroughs."""
        app = TerminalApp(self.data_dir)
        app.context.auth_controller.register_student(
            "Temp",
            "Student",
            "12345678",
            "temp.student@student.monash.edu",
            "Student123",
            "0499000000",
        )
        choices = iter(["4", "5"])
        app.renderer.choice = lambda _prompt="Choose an option: ": next(choices)
        app.renderer.choice_or_back = lambda prompt: "admin@monash.edu" if prompt == "Admin email" else None
        app.renderer.secret_or_back = lambda prompt: "Admin1234!" if prompt == "Admin password" else None
        app.renderer.yes_no_or_back = lambda _prompt: True
        app.renderer.pause = lambda: None

        app.run()

        account = app.context.auth_controller.auth_service.account_repository.find_by_email(
            "temp.student@student.monash.edu"
        )
        self.assertIsNone(account)

    def test_register_student_accepts_password_without_special_character(self):
        """Ensure the password policy does not require an undocumented special character."""
        student = self.context.auth_controller.register_student(
            "Mia",
            "Wong",
            "10001000",
            "mia.wong@student.monash.edu",
            "Student123",
            "0499000000",
        )
        self.assertEqual(student.email, "mia.wong@student.monash.edu")
        self.assertEqual(student.phone, "0499000000")

    def test_registration_csv_free_text_neutralises_formulas(self):
        """Ensure formula-leading names are safe when persisted to CSV."""
        self.context.auth_controller.register_student(
            "=HYPERLINK(\"http://example.test\")",
            "Formula",
            "10001006",
            "formula.student@student.monash.edu",
            "Student123",
            "0499000000",
        )
        with (self.data_dir / "accounts.csv").open("r", newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        row = next(item for item in rows if item["email"] == "formula.student@student.monash.edu")
        self.assertTrue(row["first_name"].startswith("'="))

    def test_register_student_rejects_invalid_phone(self):
        """Ensure registration rejects non-phone text such as ace."""
        with self.assertRaises(ValidationError):
            self.context.auth_controller.register_student(
                "Bad",
                "Phone",
                "10001004",
                "bad.phone@student.monash.edu",
                "Student123",
                "ace",
            )

    def test_missing_mobile_leading_zero_has_clear_error(self):
        """Ensure 9-digit mobile-looking input explains the missing leading zero."""
        with self.assertRaisesRegex(ValidationError, "must start with 04"):
            self.context.auth_controller.register_student(
                "Bad",
                "Phone",
                "10001005",
                "bad.mobile@student.monash.edu",
                "Student123",
                "452580124",
            )

    def test_phone_update_normalises_australian_phone_formats(self):
        """Ensure phone updates accept Australian mobile, landline, and +61 formats."""
        student = self.login_student1()
        updated = self.context.student_controller.update_phone(student.account_id, "+61 412 345 678")
        self.assertEqual(updated.phone, "0412345678")
        updated = self.context.student_controller.update_phone(student.account_id, "03 9123 4567")
        self.assertEqual(updated.phone, "0391234567")

    def test_phone_update_rejects_invalid_phone(self):
        """Ensure invalid phone updates do not overwrite the stored phone number."""
        student = self.login_student1()
        with self.assertRaises(ValidationError):
            self.context.student_controller.update_phone(student.account_id, "ace")
        self.assertEqual(self.context.student_controller.profile(student.account_id).phone, "0400000001")

    def test_student_id_must_be_eight_digits(self):
        """Ensure text and short student IDs are rejected before account creation."""
        for student_id in ["canjena", "1234567", "123456789"]:
            with self.subTest(student_id=student_id):
                with self.assertRaises(ValidationError):
                    self.context.auth_controller.register_student(
                        "Bad",
                        "Id",
                        student_id,
                        f"{student_id}@student.monash.edu",
                        "Student123",
                        "0400000000",
                    )

    def test_registration_terminal_helpers_reject_invalid_fields_immediately(self):
        """Ensure registration prompts can reject invalid fields before final submit."""
        app = TerminalApp(self.data_dir)
        with self.assertRaisesRegex(ValidationError, "Student ID must be exactly 8 digits"):
            app._parse_new_student_id("canjena")
        with self.assertRaisesRegex(ValidationError, "Student email must use"):
            app._parse_new_student_email("nmaenna")
        with self.assertRaisesRegex(ValidationError, "Password must be at least 8 characters"):
            app._parse_registration_password("1234565")

    def test_password_policy_rejects_too_short_missing_uppercase_and_missing_number(self):
        """Ensure all confirmed password-policy requirements are enforced."""
        cases = ["Stud1", "student123", "StudentOnly"]
        for index, password in enumerate(cases, start=1):
            with self.subTest(password=password):
                with self.assertRaises(ValidationError):
                    self.context.auth_controller.register_student(
                        "Bad",
                        "Password",
                        f"2000000{index}",
                        f"{password.lower()}@student.monash.edu",
                        password,
                        "0400000000",
                    )

    def test_student_email_must_be_monash_student_email(self):
        """Ensure student self-registration requires the student Monash email domain."""
        with self.assertRaises(ValidationError):
            self.context.auth_controller.register_student(
                "Bad",
                "Email",
                "10001001",
                "bad@monash.edu",
                "Student123!",
                "0400000000",
            )

    def test_duplicate_email_and_student_id_rejected(self):
        """Ensure email and student ID uniqueness are enforced before account creation."""
        with self.assertRaises(ValidationError):
            self.context.auth_controller.register_student(
                "Duplicate",
                "Email",
                "10001002",
                "student1@student.monash.edu",
                "Student123!",
                "0400000000",
            )
        with self.assertRaises(ValidationError):
            self.context.auth_controller.register_student(
                "Duplicate",
                "Id",
                "10000001",
                "new.student@student.monash.edu",
                "Student123!",
                "0400000000",
            )

    def test_unsupported_role_registration_rejected(self):
        """Ensure unsupported role self-registration is explicitly blocked."""
        with self.assertRaises(UnsupportedFeatureError):
            self.context.auth_controller.register_with_role(
                Role.ADMIN,
                "Admin",
                "Self",
                "10001003",
                "admin.self@student.monash.edu",
                "Student123!",
                "0400000000",
            )

    def test_password_change_and_reset_are_not_supported(self):
        """Ensure password change/reset remain outside the confirmed MSSRB scope."""
        service = self.context.auth_controller.auth_service
        with self.assertRaises(UnsupportedFeatureError):
            service.change_password("student-001", "Oldpass1", "Newpass1")
        with self.assertRaises(UnsupportedFeatureError):
            service.reset_password("student1@student.monash.edu")
