# Requirements Baseline

Primary sources:
- `D:\Documents\Collection\FIT5136\Assignment\Assignment 3 (40%)\Software Requirements Specification.pdf`
- `D:\Documents\Collection\FIT5136\Assignment\Assignment 3 (40%)\MSSRB Client Requirement Notes.pdf`
- Tutor/client requirement update dated 27 April 2026, treated as authoritative where it conflicts with team-written notes.
- Tutor/client requirement update dated 2 May 2026 for confirmed large-room booking, cancellation, and no-show rules.
- Project clarification dated 13 May 2026 for package deduction transparency, no-show strikes, and admin show-confirmation correction.
- Tutor forum clarification reported 16 May 2026 for `NEWBIE20` and bookable package hours: a first booking paid with package hours cannot also use `NEWBIE20`, and that package-paid first booking means the promo is no longer applicable to later bookings.

The earlier `FIT5057` path was inspected and did not contain the required Assessment 3 files. The located FIT5136 path is used as the current reference source.

## Confirmed Scope
- Text-based terminal application.
- Python 3.13.x.
- Python standard library only.
- No database.
- Persistent data stored in CSV files.
- Exactly two roles: Student and Admin.
- Student self-registration only.
- Default admin account only.
- No password change or password reset.
- No external payment/card/bank/API workflow.
- No admin price editing.
- No equipment inventory quantity management.

## Seed Credentials
The client notes confirm the seed account emails but not passwords. The project defines these demo passwords:
- `student1@student.monash.edu` / `Student123!`
- `student2@student.monash.edu` / `Student123!`
- `student3@student.monash.edu` / `Student123!` for seeded admin status/no-show demonstration data.
- `student4@student.monash.edu` / `Student123!` for seeded cancellation and live ban-activation demonstration data.
- `admin@monash.edu` / `Admin1234!`

Password validation enforces only confirmed rules: minimum 8 characters, at least one uppercase letter, and at least one number. A special character is not required by the validator.

## Registration Input Decisions
- Student email must use `@student.monash.edu` and must be unique.
- Student ID must be unique.
- The source documents do not provide a formal Monash student ID format. For this terminal prototype, MSSRB accepts an 8-digit numeric student ID, such as `30874157`, so obvious text input can be rejected immediately during registration.

## Room and Booking Decisions
- Room prices are fixed by room type:
  - small: AUD 10/hr
  - medium: AUD 40/hr
  - large: AUD 80/hr
- Availability is calculated from opening hours, active bookings, student overlap, booking rules, and student eligibility.
- Booking checkout creates no booking and deducts no funds/package/deposit before final confirmation.
- Large rooms must be booked at least 24 hours in advance and for at least 2 hours.
- Package hours apply only to small-room bookings. One package hour covers one small-room booking hour. If a booking needs more hours than the first available package row has remaining, the system consumes the oldest purchased package first and may combine multiple package rows. Checkout shows the package IDs and hours that will be deducted before confirmation.
- `NEWBIE20` applies only to the first eligible small-room booking, is not reusable, and cannot be combined with package-hour payment. If the student's first booking is paid with package hours, `NEWBIE20` is no longer applicable to later bookings because the first-booking eligibility has been consumed.
- Additional equipment is one unlimited bundle with AUD 100 deposit.
- Large-room late cancellation is assessed less than 4 hours before the booking start time. A confirmed late cancellation refunds 30% of the room payment and records one late-cancellation strike.
- Admin check-in is allowed after the booking starts but not in the final 15 minutes of the slot. In the final 15 minutes or after the slot, admin records no-show instead.
- No-show penalties follow the current baseline: small rooms refund 20% and forfeit 80%; medium and large rooms refund 0% and forfeit the full room payment. No-show and late cancellation both record conduct strikes. Three conduct strikes trigger a 90-day booking ban.
- If a no-show booking had additional equipment requested, the equipment deposit is refunded because the equipment was not issued through check-in.
- If package hours were used for a small-room no-show, the same refund rate is applied to the package entitlement: 20% of package hours are restored and 80% are forfeited.
- Admin can correct a booking from `NO_SHOW` back to `CONFIRMED`. This removes the no-show strike linked to that booking and removes an active ban if fewer than three conduct strikes remain after the correction. Existing financial audit rows from the no-show action are preserved rather than deleted.

## Unsupported Old Material
Older A1/A2 ideas about admin availability status editing, admin price editing, equipment inventory, external payment, extra roles, and password reset/change are not implemented.
