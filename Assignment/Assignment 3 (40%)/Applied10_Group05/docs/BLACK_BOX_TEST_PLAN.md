# Black-Box Test Plan

Use `python main.py` from the project root. Reset demo data from the main menu before manual testing when a clean state is needed; option 4 asks for admin credentials before rewriting CSV data. Reset immediately before testing `BOOKING-DEMO-BAN-TRIGGER`, because that late-cancellation booking is generated within the next 30 minutes.

## 1. Happy Path Student Registration/Login
- Precondition: demo data reset.
- Account: new student.
- Steps: choose Register, enter valid names, a unique 8-digit student ID such as `30874157`, `new@student.monash.edu`, `Student123!`, and a valid Australian phone such as `+61 412 345 678`, then log in.
- Expected: registration succeeds, the phone is stored in domestic 10-digit format, and student menu opens.
- Data: `accounts.csv`.

## 1A. Invalid Phone Update
- Account: `student1@student.monash.edu` / `Student123!`.
- Steps: choose View profile, choose Edit phone number, enter `ace`; then repeat and enter `+61 412 345 678`.
- Expected: profile details are shown in an aligned ASCII table. `ace` is rejected locally and stored phone stays `0400000001`; the valid number is saved/displayed as `0412345678`.
- Data: `accounts.csv`.

## 2. Happy Path Small Room Booking
- Account: `student1@student.monash.edu` / `Student123!`.
- Steps: choose Make booking, select a room from the numbered room list, enter valid future date/time using either `YYYY-MM-DD` or `DD/MM/YYYY`, 1 hour, no package, no promo, no equipment, confirm checkout, then choose View bookings from the student main menu.
- Expected: checkout review appears before confirmation, booking confirmed after confirmation, and the new booking appears in View bookings. No raw room ID memorisation is required.
- Data: `bookings.csv`, `transactions.csv`.

## 2A. Room Search and Capacity Filter
- Account: `student1@student.monash.edu` / `Student123!`, or use Browse Rooms before login.
- Steps: choose Browse Rooms, select Filter/change filters, enter room type `MEDIUM`, minimum capacity `5`, optional building/location keywords, and optionally a date/time/duration.
- Expected: only matching rooms are shown as numbered results with room IDs, opening hours, and details. Invalid filter input can be retried or abandoned without returning abruptly to the main menu.
- Data: no data changed.

## 3. Invalid Registration
- Steps: register with text student ID such as `canjena`, non-student email, duplicate email/student ID, or weak password.
- Expected: clear field-level error where possible, no account created.
- Data: `accounts.csv`.

## 4. Room Conflict/Double Booking
- Steps: create one booking for a room/time, then try same room/time with another student.
- Expected: second booking rejected.
- Data: `bookings.csv`.

## 5. Student Overlapping Booking
- Steps: student books one room, then tries another room with overlapping time.
- Expected: overlap rejected.
- Data: `bookings.csv`.

## 6. Booking More Than 3 Weeks Ahead
- Steps: try any room more than 21 days from current app date.
- Expected: booking date is rejected immediately after date entry, before start time or duration is requested.
- Data: none changed.

## 7. Medium Room Advance Rule
- Steps: try `ROOM-MEDIUM-1` less than 3 hours before start.
- Expected: booking rejected.
- Data: none changed.

## 8. Large Room Advance Rule
- Steps: try `ROOM-LARGE-1` less than 24 hours before start.
- Expected: booking rejected.
- Data: none changed.

## 8A. Large Room Minimum Duration
- Steps: try `ROOM-LARGE-1` for 1.5 hours at a valid time more than 24 hours ahead.
- Expected: booking rejected because large rooms require at least 2 hours.
- Data: none changed.

## 9. Insufficient Funds
- Precondition: use tests or manually reduce balance in CSV.
- Steps: attempt booking above available internal balance.
- Expected: checkout rejected, no booking or deduction.
- Data: no new booking.

## 10. Invalid Top-Up Amount
- Steps: open Wallet & History, choose Add funds, then top up `0`, negative amount, or `1000.01`.
- Expected: clear error.
- Data: `transactions.csv` unchanged for invalid input.

## 11. Package Purchase and Small-Room Use
- Account: `student1@student.monash.edu` / `Student123!`.
- Steps: after reset, open Wallet & History and view package usage to show `PKG-DEMO-S1-LOW` with 0.5h and `PKG-DEMO-S1-FULL` with 12.0h through readable labels; purchase another package from Wallet & History; book a 1.5h small-room slot with package option enabled.
- Expected: package purchase deducts AUD 100. The 1.5h booking charges AUD 0.00 room payment, shows the package IDs/hours to be deducted at checkout, exhausts the 0.5h package, and consumes 1.0h from the next package. Package use is small-room only; multiple package rows may be combined oldest first.
- Data: `packages.csv`, `transactions.csv`, `bookings.csv`.

## 12. NEWBIE20 First-Use and Reuse Prevention
- Steps: use `NEWBIE20` on first small-room booking, then try it again. In a separate reset, purchase a small-room package, try the first small-room booking with both package hours and `NEWBIE20`, then book with package hours only and try `NEWBIE20` on the next booking.
- Expected: first cash-paid small-room booking discounts room charge and second use is rejected. Trying `NEWBIE20` on a medium or large room is also rejected. Trying `NEWBIE20` while package hours are applied is rejected, and a package-paid first booking makes `NEWBIE20` unavailable for later bookings.
- Data: `promo_redemptions.csv`, `bookings.csv`, `packages.csv`, `transactions.csv`.

## 13. Additional Equipment Deposit
- Steps: book with additional equipment.
- Expected: AUD 100 deposit held after confirmation only.
- Data: `deposits.csv`, `transactions.csv`.

## 14. Cancellation With Late Strike
- Account: `student4@student.monash.edu` / `Student123!`.
- Steps: cancel `BOOKING-DEMO-CANCEL-DECLINE` and answer no to confirmation; cancel `BOOKING-DEMO-CANCEL-ONTIME` and confirm; then cancel `BOOKING-DEMO-BAN-TRIGGER` and confirm.
- Expected: declining the first cancellation changes nothing. On-time cancellation changes status to `CANCELLED`, refunds AUD 10 room payment plus AUD 100 deposit, and adds no strike. The ban-trigger booking is late, refunds AUD 5, records one strike, and may create the ban described in test 15.
- Data: `bookings.csv`, `strikes.csv`, `transactions.csv`, `deposits.csv`.

## 14A. Large Room Late Cancellation
- Steps: create a valid 2-hour large-room booking more than 24 hours ahead, then cancel it less than 4 hours before the start time.
- Expected: cancellation review appears first. If confirmed, booking is cancelled, 30% room refund applies, and one late-cancellation strike is recorded. Cancelling more than 4 hours before start remains on-time and gives a full room refund.
- Data: `bookings.csv`, `strikes.csv`, `transactions.csv`.

## 15. Three-Strike Booking Ban
- Account: `student4@student.monash.edu` / `Student123!`.
- Steps: after reset, student 4 already has two strikes. Confirm cancellation of `BOOKING-DEMO-BAN-TRIGGER`, then try making any new booking.
- Expected: third conduct strike creates a 90-day active ban; new booking is rejected with a banned-until date. `student2@student.monash.edu` can also be used to show an already-active seeded ban. Late-cancellation strikes and no-show strikes count together.
- Data: `strikes.csv`, `bans.csv`.

## 15A. Student Ban Status Visibility
- Account: `student2@student.monash.edu` / `Student123!` after demo reset.
- Steps: log in, read the Student Menu before choosing an option, choose View profile, then open Wallet & History and View strikes and bans.
- Expected: the Student Menu shows a short active-ban notice with the banned-until date. The student can also see current booking status, ban status, ban reason, ban start date, ban expiry date, and the booking-access reactivation date in aligned ASCII tables. The ban reason and reactivation date are visible without admin access.
- Data: `bans.csv`, `strikes.csv`.

## 15B. Wallet and History Table Formatting
- Account: `student1@student.monash.edu` / `Student123!` after demo reset.
- Steps: choose Wallet & History, then View money history, View package usage, View strikes and bans, and View full activity summary.
- Expected: account summary, money history, package usage, booking history, and conduct history use aligned ASCII tables created with standard Python formatting only. No table-formatting library is required.
- Data: `bookings.csv`, `transactions.csv`, `packages.csv`, `strikes.csv`, `bans.csv`.

## 16. Admin Room Creation
- Account: `admin@monash.edu` / `Admin1234!`.
- Steps: choose Create room, read the example guide, first submit blank room name/building/location values, then create a room with valid type/capacity/opening hours. Use characteristics for optional study-space notes such as quiet area, natural light, or writable wall.
- Expected: the guide explains room name, building, location, characteristics, opening hours, and each room type's allowed capacity range and fixed hourly price. Blank room name, building, and location values are rejected locally with a retry prompt. Room review appears before confirmation; confirmed room appears in room list with fixed type price. Invalid type, capacity, or opening hours can also be retried locally.
- Data: `rooms.csv`, `opening_hours.csv`.

## 17. Admin Opening-Hours Update
- Steps: choose Update opening hours, select the room from the numbered list, enter valid opening hours that do not conflict with active bookings, and confirm.
- Expected: current opening hours are visible before editing; update succeeds after confirmation; invalid/conflicting hours are rejected with retry/back options. Overnight or 24-hour schedules are rejected as outside confirmed scope.
- Data: `opening_hours.csv`.

## 18. Admin Delete Room Blocked
- Steps: choose Delete room, select the room from the numbered list, review the deletion warning, and confirm a room with an active/future booking.
- Expected: the review warns that deletion removes the room from the active catalogue and that a safety check refuses deletion when active/future bookings depend on the room. If the confirmation is declined, no room record changes.
- Data: `rooms.csv` unchanged.

## 19. Admin Check-In/Check-Out
- Steps: after reset, choose Check out booking and select `BOOKING-DEMO-CHECKOUT`; first decline the confirmation, then repeat and confirm with equipment returned without damage.
- Expected: declined check-out changes nothing. Confirmed check-out changes status to `CHECKED_OUT` and refunds the held equipment deposit.
- Data: `bookings.csv`.

## 19A. Admin No-Show
- Account: `admin@monash.edu` / `Admin1234!`.
- Steps: choose Mark booking no-show and use the seeded confirmed bookings `BOOKING-DEMO-NOSHOW-SMALL`, `BOOKING-DEMO-NOSHOW-MEDIUM`, and `BOOKING-DEMO-NOSHOW-LARGE`. For one booking, decline confirmation first, then repeat and confirm.
- Expected: declined no-show changes nothing. Confirmed small-room no-show changes status to `NO_SHOW`, restores 0.2 package hours, refunds the AUD 100 equipment deposit, and records one `NO_SHOW` strike. Confirmed medium and large no-shows forfeit the full room payment, record `NO_SHOW_FORFEITURE`, and record one `NO_SHOW` strike each.
- Data: `bookings.csv`, `transactions.csv`, `deposits.csv`, `strikes.csv`, `bans.csv` if a third conduct strike is reached.

## 19B. Admin Confirm Show / Revert No-Show
- Account: `admin@monash.edu` / `Admin1234!`.
- Steps: after marking a booking no-show, choose Confirm show / revert no-show, select the no-show booking, decline once, then repeat and confirm.
- Expected: declining changes nothing. Confirming changes booking status from `NO_SHOW` back to `CONFIRMED`, removes the linked no-show strike, and removes an active ban if fewer than three conduct strikes remain. Financial audit rows from the earlier no-show action remain visible.
- Data: `bookings.csv`, `strikes.csv`, `bans.csv`; `transactions.csv` remains append-only.

## 20. Equipment Return/Damage Deposit Handling
- Steps: check out equipment booking with no damage, then with damage in a separate booking.
- Expected: no damage refunds deposit; damage retains/deducts relevant amount.
- Data: `deposits.csv`, `transactions.csv`.
