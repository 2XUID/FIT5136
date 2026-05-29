"""
Expose authentication use cases to terminal boundaries and tests.

The controller delegates validation and persistence decisions to AuthService so
menu code does not duplicate account rules.
"""

from mssrb.entity.account import Account
from mssrb.entity.enums import Role
from mssrb.entity.student import Student
from mssrb.service.auth_service import AuthService


class AuthController:
    """
    Coordinate student registration and login requests.

    The controller keeps boundary code focused on terminal input/output and
    delegates account rules to AuthService.
    """

    def __init__(self, auth_service: AuthService) -> None:
        """
        Create an auth controller with its service dependency.

        auth_service performs registration, login, and profile-update rules.
        """
        self.auth_service = auth_service

    def register_student(
        self,
        first_name: str,
        last_name: str,
        student_id: str,
        email: str,
        password: str,
        phone: str,
    ) -> Student:
        """
        Register a student through AuthService.

        The submitted name, student ID, email, password, and phone values are
        passed through to the service. The created Student is returned.
        """
        return self.auth_service.register_student(
            first_name,
            last_name,
            student_id,
            email,
            password,
            phone,
        )

    def register_with_role(self, role: Role, *args, **kwargs) -> Student:
        """
        Delegate role-specific registration, which supports students only.

        role selects the requested account type. Additional arguments are passed
        through to AuthService, and the created Student is returned.
        """
        return self.auth_service.register_with_role(role, *args, **kwargs)

    def login(self, email: str, password: str) -> Account:
        """
        Authenticate an account by email and password.

        email and password come from the boundary login form. The authenticated
        Account is returned.
        """
        return self.auth_service.login(email, password)
