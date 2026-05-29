# Monash Smart Study Room Booking System (MSSRB)

FIT5136 Assessment 3 Part A, Applied10 Group05.

MSSRB is a Python 3.13 text-based terminal application for student study-room booking and admin room/status management. It uses Object-Oriented Programming and CSV persistence only.

## Technical Requirements
- Language: Python 3.13.x
- Libraries: Python standard library only
- Database: none
- Persistence: CSV files in `data/`
- Main command: `python main.py`
- Test command: `python -m unittest discover -s tests`

## Demo Accounts
The confirmed account emails come from the client notes. The seed passwords are team-defined and documented here.

| Role | Email | Password |
| --- | --- | --- |
| Student | `student1@student.monash.edu` | `Student123!` |
| Student | `student2@student.monash.edu` | `Student123!` |
| Student | `student3@student.monash.edu` | `Student123!` |
| Student | `student4@student.monash.edu` | `Student123!` |
| Admin | `admin@monash.edu` | `Admin1234!` |

Password validation follows the confirmed requirement only: at least 8 characters, at least one uppercase letter, and at least one number. The application does not require a special character, although seed passwords include `!`.
Passwords are stored with salted PBKDF2-SHA256 hashes in CSV. Older SHA-256-only hashes are still accepted long enough to migrate them after a successful login.

Student registration uses an 8-digit numeric student ID input rule for this terminal prototype. Student ID and email must both be unique.

## Repository Structure
```text
main.py
data/                         CSV seed and runtime data
src/mssrb/
  boundary/                   Terminal menus and rendering
  controller/                 Use-case orchestration
  entity/                     Domain data classes and enums
  repository/                 CSV persistence
  service/                    Business rules
  validator/                  Input validation
  util/                       Constants, clock, money, security
tests/                        unittest regression tests
docs/                         Baseline, traceability, test plan, demo flow, handoff
diagrams/                     PlantUML diagrams
```

## Windows Run Instructions
```powershell
Set-Location "~\Applied10_Group05"
py -3.13 main.py
```

If `py` is unavailable:

```powershell
python main.py
```

## Mac Run Instructions
```bash
cd /path/to/Applied10_Group05
python3.13 main.py
```

## PyCharm Instructions
1. Open `~\Applied10_Group05`.
2. Configure a Python 3.13 interpreter.
3. Run `main.py`.
4. Set working directory to the project root if PyCharm asks.

## Terminal Use
Run the application and use numbered menus. The app supports:
- student registration and login
- table-formatted profile view with confirmed Australian phone-only edit
- numbered room browsing with opening hours and filtering by type, capacity, building/location keyword, and selected date/time availability
- booking checkout review and confirmation without memorising room IDs
- student main-menu booking list and cancellation workflows
- active booking-ban notice on the student main menu when booking access is suspended
- table-formatted Wallet & History menu for balance, internal top-up, package purchase/usage, money history, strikes, and detailed ban status/reason/reactivation information
- small-room package use with checkout package-ID deduction details
- promo code `NEWBIE20`, limited to the first eligible small-room booking and not combinable with package-hour payment
- cancellation preview/confirmation, strikes, and ban display
- admin room management with opening-hour display, numbered room selection, and confirmation before changes
- admin check-in/check-out, no-show recording, confirm-show correction, and deposit handling through numbered booking selection

Unsupported actions such as password reset, password change, admin price editing, equipment quantity management, external payment, and extra roles are intentionally absent.

## Reset Mock Data
Option 4 on the main menu resets demo CSV data after admin credential confirmation.

Manual reset:

```powershell
Remove-Item data\*.csv
python main.py
```

The application recreates seed CSV files when no account/room data exists.
Demo reset creates relative-date evidence for package use, multiple package consumption, cancellation preview/decline, on-time cancellation, live third-strike ban activation, active ban display, admin check-out, small/medium/large no-show handling with no-show strikes, equipment deposits, and profile phone editing. Reset demo data immediately before demonstrating the live late-cancellation ban trigger because that booking is generated within the next 30 minutes.

## CSV Persistence
CSV files are stored in `data/`:
- `accounts.csv`
- `rooms.csv`
- `opening_hours.csv`
- `bookings.csv`
- `transactions.csv`
- `packages.csv`
- `promo_redemptions.csv`
- `deposits.csv`
- `strikes.csv`
- `bans.csv`

No database is used.

## Running Tests
Windows:

```powershell
py -3.13 -m unittest discover -s tests
```

Cross-platform:

```bash
python -m unittest discover -s tests
```

Current suite covers authentication, student ID validation, password policy, password hash migration, hidden password prompts, Australian phone validation, funds, negative ledger guardrails, package deduction details, promo, room pricing, calculated availability, booking rules, checkout safety, cancellation preview, no-show/late strikes, bans, room deletion blocking, admin-gated demo reset, HD demo seed completeness, seeded cancellation/no-show flows, admin check-in/check-out/no-show/confirm-show correction, deposit handling, CSV formula neutralisation, room filter input feedback, dual date parsing, and terminal retry/back helpers.

For marker rehearsal, use `docs/DEMO_FLOW_GUIDE.md` as the step-by-step terminal demonstration script.

AI assistance is acknowledged in `docs/AI_ACKNOWLEDGEMENT.md`.

## Troubleshooting
- `ModuleNotFoundError: mssrb`: run commands from the project root.
- Wrong Python version: check `python --version` or `py -3.13 --version`.
- Demo login fails: reset mock data from the main menu or delete `data/*.csv` and rerun.
- Booking rejected: check opening hours, advance booking rules, booking limit, ban status, conflicts, and internal balance.

## Known Limitations and Open Issues
- Large rooms require at least 24 hours' advance booking and a minimum 2-hour duration. Late cancellation less than 4 hours before start refunds 30%; no-show forfeits the full room payment.
- Check-in is allowed after the booking starts but not in the final 15 minutes. Final-15-minute or later attendance is handled as admin-recorded no-show.
- No-show penalties follow the current requirement baseline. Small-room no-show refunds 20% and forfeits 80%; medium/large no-show forfeits the full room payment. No-show and late cancellation both record conduct strikes; three conduct strikes trigger a 90-day booking ban.
- Admin confirm-show correction changes a `NO_SHOW` booking back to `CONFIRMED` and removes the linked no-show strike and any active ban that no longer has three conduct strikes behind it. Financial audit rows from the earlier no-show action are kept for traceability.
- Room opening hours are same-day intervals only. Overnight hours such as `22:00-00:00` and 24-hour `00:00-00:00` schedules are not implemented because they are not confirmed in the 27 April requirement update.
- No password reset/change workflow is implemented.
- The terminal UI is marker-focused; student and admin mutation flows now use numbered choices, local retry/back prompts, and confirmation before mutation.
