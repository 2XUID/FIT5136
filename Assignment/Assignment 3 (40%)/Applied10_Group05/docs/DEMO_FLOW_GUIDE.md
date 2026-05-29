# MSSRB Demonstration Flow Guide

This guide is a marker-facing walkthrough for demonstrating the terminal
application. It complements `docs/BLACK_BOX_TEST_PLAN.md`: the black-box plan
states scenarios, while this guide gives a practical presentation order,
accounts to use, and invalid-input examples that produce distinct terminal
messages.

Run from the repository root:

```powershell
python main.py
```

Before a full demonstration, reset demo data from the public menu:

```text
4. Reset demo data
Admin email: admin@monash.edu
Admin password: Admin1234!
Reset all demo CSV data? y
```

The reset creates relative-date demo records. Run it immediately before showing
the `student4` live late-cancellation ban trigger because that booking is seeded
near the current time.

## Demo Account Map

| Account | Password | Best demonstration use |
| --- | --- | --- |
| `student1@student.monash.edu` | `Student123!` | Normal student flows: profile, phone edit, room browse, booking, wallet, package, promo, histories |
| `student2@student.monash.edu` | `Student123!` | Active booking-ban visibility and banned-student booking rejection |
| `student3@student.monash.edu` | `Student123!` | Seeded admin-status/no-show records; use mostly through the admin account |
| `student4@student.monash.edu` | `Student123!` | Cancellation decline, on-time cancellation, live third-strike ban trigger |
| `admin@monash.edu` | `Admin1234!` | Room management and booking status workflows |

No additional seed account is required for full functional demonstration.
Registration itself creates the temporary account needed to show the new-student
path.

## Public Menu Functions

### Invalid Public Menu Option

From the public menu, enter a value outside `1-5`.

Expected:

```text
Error: Invalid menu option.
```

### Login Failure and Retry

Choose `Log in`, then enter:

```text
Email: student1@student.monash.edu
Password: wrong
```

Expected:

```text
Error: Invalid email or password.
1. Retry login
2. Back to main menu
```

Choose `1` to retry, or `2` to return.

### Demo Reset Guardrails

Choose `Reset demo data`, then demonstrate both invalid guard paths:

```text
Admin email: student1@student.monash.edu
Admin password: Student123!
```

Expected:

```text
Error: Admin account required.
```

Then try a wrong admin password:

```text
Admin email: admin@monash.edu
Admin password: wrong
```

Expected:

```text
Error: Admin authentication failed.
```

Finally use `admin@monash.edu` / `Admin1234!`, answer `n`, then repeat and
answer `y` to show both cancel and successful reset outcomes.

## Registration Demonstration

Use the public menu option `Register student`. These invalid inputs produce
distinct messages and should be shown separately.

| Prompt | Input | Expected error |
| --- | --- | --- |
| `First name` | blank | `Error: First name is required.` |
| `Last name` | blank | `Error: Last name is required.` |
| `Student ID (8 digits)` | `canjena` | `Error: Student ID must be exactly 8 digits.` |
| `Student ID (8 digits)` | `10000001` | `Error: Student ID already exists.` |
| `Monash student email` | `demo@gmail.com` | `Error: Student email must use @student.monash.edu.` |
| `Monash student email` | `student1@student.monash.edu` | `Error: Student email already exists.` |
| `Password` | `Short1` | `Error: Password must be at least 8 characters.` |
| `Password` | `student123` | `Error: Password must include at least one uppercase letter.` |
| `Password` | `StudentOnly` | `Error: Password must include at least one number.` |
| `Australian phone number` | `fania` | `Error: Phone number must be a valid Australian mobile or landline number.` |
| `Australian phone number` | `412345678` | `Error: Australian mobile numbers must start with 04. Did you mean to add a leading 0?` |
| `Australian phone number` | `1203102301` | `Error: Phone number must be a valid Australian mobile or landline number, for example 04XXXXXXXX or 03XXXXXXXX.` |

Then complete a successful registration:

```text
First name: Demo
Last name: Student
Student ID (8 digits): 30874157
Monash student email: demo.student@student.monash.edu
Password: Student123
Australian phone number: +61 412 345 678
```

Expected:

```text
Success: Student registered: demo.student@student.monash.edu
```

## Public Room Browsing

Choose `Browse rooms`.

Demonstrate:

1. Select a numbered room to show room details.
2. Enter an invalid room/menu number, such as `99`.
3. Choose `Filter / change filters`.
4. Enter invalid and valid filter values.

Distinct invalid filter examples:

| Prompt | Input | Expected error |
| --- | --- | --- |
| Room type | `tiny` | `Error: Room type must be SMALL, MEDIUM, LARGE, or blank.` |
| Minimum capacity | `abc` | `Error: Minimum capacity must be a whole number or blank.` |
| Minimum capacity | `0` | `Error: Minimum capacity must be greater than 0.` |
| Date | `32/99/2026` | `Error: Date must use YYYY-MM-DD or DD/MM/YYYY format.` |
| Start time | `9am` | `Error: Start time must use HH:MM format.` |
| Duration | `abc` | `Error: Enter a valid number.` |

Then apply a valid filter:

```text
Room type: MEDIUM
Minimum capacity: 5
Building keyword: Woodside
Location keyword: Clayton
Date: blank
```

Expected: only matching rooms remain visible. The numbered prompt range expands
or shrinks dynamically based on the number of visible rooms plus the three menu
actions.

## Student 1: Normal Student Demonstration

Log in as:

```text
student1@student.monash.edu
Student123!
```

### Profile and Phone Editing

Choose `View profile`, then `Edit phone number`.

Distinct invalid phone examples:

| Input | Expected error |
| --- | --- |
| `fania` | `Error: Phone number must be a valid Australian mobile or landline number.` |
| `412345678` | `Error: Australian mobile numbers must start with 04. Did you mean to add a leading 0?` |
| `1203102301` | `Error: Phone number must be a valid Australian mobile or landline number, for example 04XXXXXXXX or 03XXXXXXXX.` |

Then enter the current phone to show unchanged handling:

```text
New Australian phone number: 0400000001
```

Expected:

```text
Phone number is unchanged.
```

Then enter a valid update and first decline:

```text
New Australian phone number: +61 412 345 678
Save this phone number? n
```

Expected:

```text
Phone update cancelled. No profile changes were saved.
```

Repeat with `y` to show success:

```text
Success: Phone number updated. Other profile fields are read-only.
```

### Browse Rooms and Room Details

Choose `Browse rooms`.

Demonstrate:

1. Select `ROOM-SMALL-1`.
2. Show details, fixed price, opening hours, equipment, and characteristics.
3. Choose `Book this room`, then use `0` or `back` at a prompt to show local back behaviour.
4. Return to room results.

### Booking Request Validation

Choose `Make booking` and select a room.

Show these validation branches:

| Field | Input | Expected error |
| --- | --- | --- |
| Date | past date | `Error: Booking must be in the future.` |
| Date | more than 21 days ahead | `Error: Booking must be no more than 3 weeks in advance.` |
| Start time | `9am` | `Error: Start time must use HH:MM format.` |
| Duration | `0` | `Error: Booking duration must be positive.` |
| Duration | `1.25` | `Error: Booking duration must use 0.5-hour increments.` |
| Medium duration | `1.5` | `Error: Medium room minimum duration is 2.0 hours.` |
| Large duration | `1.5` | `Error: Large room minimum duration is 2.0 hours.` |
| Medium start | less than 3 hours ahead | `Error: Medium room must be booked at least 3.0 hours before start time.` |
| Large start | less than 24 hours ahead | `Error: Large room must be booked at least 24.0 hours before start time.` |

### Checkout Review Branches

For a valid small-room booking, demonstrate checkout before mutation:

1. Prepare booking with no package, no promo, no equipment.
2. At the checkout review, choose `Modify booking details`.
3. Re-enter valid details.
4. At the checkout review, choose `Cancel checkout`.
5. Repeat and finally choose `Confirm booking`.

Expected review fields include room, location, date/time, duration, hourly rate,
room charge, package hours, promo discount, equipment deposit, and final amount
due. No booking or balance mutation occurs until confirm.

### Package and Promo Branches

From `Wallet & History`, choose `View package usage` first. After reset,
student 1 has:

```text
PKG-DEMO-S1-LOW: 0.5h remaining
PKG-DEMO-S1-FULL: 12.0h remaining
```

Then demonstrate:

1. `Purchase small-room package`, answer `n`, confirm no mutation.
2. Repeat and answer `y`, expecting package purchase success.
3. Book a 1.5h small room using package hours. Checkout should show multiple
   package IDs/hours where applicable.
4. Try package hours on a medium room. Expected:

```text
Error: Package hours can only be used for small room bookings.
```

Promo examples:

| Scenario | Expected |
| --- | --- |
| `NEWBIE20` on first eligible cash-paid small room | checkout shows promo discount |
| `NEWBIE20` on medium/large room | `Error: NEWBIE20 is only available for the first eligible small-room booking.` |
| `NEWBIE20` with package hours | `Error: NEWBIE20 cannot be used with package hours.` |
| invalid promo such as `SAVE50` | `Error: Unsupported promo code.` |
| reuse after first booking | `Error: NEWBIE20 is only available for the first eligible small-room booking.` |

### Equipment Deposit and Insufficient Funds

For a normal small-room booking, answer `y` to:

```text
Request additional equipment bundle with AUD 100 deposit?
```

Expected: checkout shows `Equipment deposit: AUD 100.00`, and confirmation
creates a held deposit only after final confirmation.

To demonstrate insufficient funds without editing CSV, attempt a large-room
booking that exceeds the current internal balance, such as a long same-day
opening-window booking more than 24 hours ahead. Expected:

```text
Error: Insufficient internal balance for checkout.
```

The exact duration depends on the visible opening hours and current balance.

### Wallet and History

Choose `Wallet & History`.

Show each option:

1. `Add funds`
2. `Purchase small-room package`
3. `View money history`
4. `View package usage`
5. `View strikes and bans`
6. `View full activity summary`

Distinct top-up errors:

| Input | Expected error |
| --- | --- |
| `abc` | `Error: Enter a valid number.` |
| `0` | `Error: Top-up amount must be greater than AUD 0.` |
| `-1` | `Error: Top-up amount must be greater than AUD 0.` |
| `1000.01` | `Error: Single top-up must not exceed AUD 1000.` |

Then enter `50` and show:

```text
Success: Top-up recorded. New balance: ...
```

## Student 2: Active Ban Demonstration

Log in as:

```text
student2@student.monash.edu
Student123!
```

Expected immediately on the student menu:

```text
Booking access: BANNED until YYYY-MM-DD.
```

Show:

1. `View profile`: booking status, ban reason, ban started, ban expires,
   reactivation date.
2. `Wallet & History` -> `View strikes and bans`.
3. `Make booking`: after choosing a room/date/time, checkout should reject:

```text
Error: Student is banned from new bookings until YYYY-MM-DD.
```

The student can still view profile/history while banned.

## Student 4: Cancellation and Live Ban Trigger

Reset demo data immediately before this section.

Log in as:

```text
student4@student.monash.edu
Student123!
```

Choose `Cancel booking`.

Demonstrate:

1. Select `BOOKING-DEMO-CANCEL-DECLINE`.
2. Show cancellation review.
3. Answer `n`.

Expected:

```text
Cancellation cancelled. No booking, refund, strike, ban, package, or deposit record was changed.
```

Then:

1. Select `BOOKING-DEMO-CANCEL-ONTIME`.
2. Confirm.

Expected: full room/deposit refund, no strike.

Finally:

1. Select `BOOKING-DEMO-BAN-TRIGGER`.
2. Confirm.

Expected: late cancellation, partial refund, one strike, and a 90-day booking
ban if this is the third conduct strike.

Try making a booking afterward. Expected:

```text
Error: Student is banned from new bookings until YYYY-MM-DD.
```

## Admin Demonstration

Log in as:

```text
admin@monash.edu
Admin1234!
```

### View Rooms

Choose `View rooms`. Show fixed prices, capacities, opening hours, equipment,
and notes.

### Create Room

Choose `Create room`. Show guide text first, then invalid field branches:

| Prompt | Input | Expected error |
| --- | --- | --- |
| Room name | blank | `Error: Room name is required.` |
| Building | blank | `Error: Building is required.` |
| Location | blank | `Error: Location is required.` |
| Room type | `TINY` | `Error: Room type must be SMALL, MEDIUM, or LARGE.` |
| Capacity | `abc` | `Error: Capacity must be a whole number.` |
| SMALL capacity | `3` | `Error: Small room capacity must be between 1 and 2.` |
| Open time | `8am` | `Error: Time must use HH:MM format.` |
| Close time | before/equal open time | `Error: Opening time must be before closing time on the same day. Overnight or 24-hour room hours are outside the confirmed scope.` |

Then enter a valid room:

```text
Room name: Demo Quiet Room
Building: Demo Building
Location: Clayton Campus, Demo Level
Room type: SMALL
Capacity: 2
Characteristics: Demo room for marker walkthrough
Open time: 08:00
Close time: 18:00
Confirm and create this room record? y
```

Expected:

```text
Success: Room created: <new room id>. Price remains fixed by room type.
```

### Update Standard Equipment

Choose `Update standard equipment`.

Demonstrate:

1. Select a room.
2. Enter new equipment description.
3. Answer `n`.
4. Repeat and answer `y`.

Expected success:

```text
Success: Standard equipment description updated. Room price was not changed.
```

### Update Opening Hours

Choose `Update opening hours`.

Show invalid opening hour examples:

| Input | Expected error |
| --- | --- |
| `8am` | `Error: Time must use HH:MM format.` |
| `22:00` then `08:00` | `Error: Opening time must be before closing time on the same day. Overnight or 24-hour room hours are outside the confirmed scope.` |

Then try changing hours for a room with active/future bookings so the service
blocks it:

```text
Error: Opening-hours update conflicts with active/future bookings.
```

For the newly created demo room with no bookings, enter valid hours and confirm.

### Delete Room

Choose `Delete room`.

Show both paths:

1. Select a seeded room with active/future bookings and confirm. Expected:

```text
Error: Room cannot be deleted while active/future bookings exist.
```

2. Select the newly created demo room and first decline. Expected:

```text
Room deletion cancelled. No room record was changed.
```

3. Repeat and confirm. Expected:

```text
Success: Room deleted from active catalogue.
```

### View Bookings

Choose `View bookings`. Show numbered booking rows, student account, room,
start time, duration, equipment request, and status.

### Check In

Choose `Check in booking`.

Show:

| Scenario | Expected |
| --- | --- |
| Confirmed booking before start time | `Error: Check-in can only occur after the booking start time.` |
| Confirmed booking in final 15 minutes or after slot | `Error: Booking is too late to check in; mark it as no-show instead.` |
| Valid confirmed booking after start but before final 15 minutes | `Success: Booking checked in.` |

The exact available booking depends on reset time. If the demo clock timing does
not expose a valid check-in slot, use the seeded checked-in booking for the
check-out flow and mention the timing rule.

### Check Out and Deposit Handling

Choose `Check out booking`.

Use seeded `BOOKING-DEMO-CHECKOUT`.

First decline:

```text
Confirm check-out and deposit handling? n
```

Expected:

```text
Check-out cancelled. No booking, deposit, or transaction record was changed.
```

Repeat and answer `y` to equipment returned without damage. Expected:

```text
Success: Booking checked out and deposit handling recorded.
```

To show damage handling, create/check-in another equipment booking or use a test
fixture state, then answer:

```text
Equipment returned without damage? n
Damage or retained deposit amount: 40
Damage or non-return description: Monitor cable missing
Confirm check-out and deposit handling? y
```

Expected: damage deduction transaction plus partial deposit refund.

Invalid damage amount:

```text
Damage or retained deposit amount: -1
Error: Damage amount cannot be negative.
```

### Mark Booking No-Show

Choose `Mark booking no-show`.

Use seeded bookings:

```text
BOOKING-DEMO-NOSHOW-SMALL
BOOKING-DEMO-NOSHOW-MEDIUM
BOOKING-DEMO-NOSHOW-LARGE
```

First decline one no-show:

```text
Mark this booking as no-show? n
```

Expected:

```text
No-show marking cancelled. No booking, refund, package, deposit, or transaction record was changed.
```

Then confirm:

Expected outputs include:

```text
Success: Booking marked as no-show.
Cash refund: ...
Package hours restored: ...
Equipment deposit refund: ...
Strike recorded: NO_SHOW
```

Room-specific outcomes:

| Room type | Expected no-show outcome |
| --- | --- |
| Small | 20% room/package restoration, 80% forfeiture, deposit refund if equipment was requested |
| Medium | full room payment forfeiture, no cash refund |
| Large | full room payment forfeiture, no cash refund |

### Confirm Show / Revert No-Show

After marking a no-show, choose `Confirm show / revert no-show`.

First decline:

```text
Confirm this booking as show? n
```

Expected:

```text
Show confirmation cancelled. No booking, strike, or ban record was changed.
```

Repeat and confirm. Expected:

```text
Success: Booking confirmed as show.
No-show strikes removed: 1
Active bans removed: 0
```

If the removed no-show strike had created a ban and fewer than three conduct
strikes remain, `Active bans removed` should be greater than zero.

## Unsupported Scope Talking Points

If asked, explicitly state and show through absence or tested service guards:

- only `Student` and `Admin` roles exist
- admin cannot self-register
- student can edit phone only, not name/student ID/email/password
- no password reset or password change workflow
- no external payment, card, bank, API, or database
- no admin room price editing
- no equipment inventory quantity management
- availability is calculated from opening hours and bookings, not manually set

## Suggested Presentation Order

Use this order to avoid destroying useful seed state too early:

1. Public menu, login failure, reset guardrails.
2. Registration validation and successful temporary student creation.
3. Public room browse/filter.
4. `student1`: profile, phone, browse, booking checkout, wallet/package/promo.
5. `student2`: active ban visibility and booking rejection.
6. Reset demo data.
7. `student4`: cancellation decline, on-time cancellation, live ban trigger.
8. `admin`: view/create/update/delete rooms.
9. `admin`: checkout, no-show, confirm-show.

Reset demo data again whenever a destructive demo consumes the seeded booking
state needed by a later section.
