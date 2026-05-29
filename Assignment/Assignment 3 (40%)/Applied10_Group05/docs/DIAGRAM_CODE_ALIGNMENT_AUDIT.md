# Diagram-Code Alignment Audit

## 2026-05-16 Detailed Class Diagram Compaction

Scope:
- Reworked `diagrams/detailed_class_diagram.plantuml` after marker-risk review that the prior version was too close to an implementation dependency map/full code inventory.
- Rechecked the diagram using the local Week 5/Week 6 detailed-class-diagram material, A3 Part A requirements, A3 final rubric, A2 initial PlantUML, current requirements baseline, and the detailed-class-diagram GPT review guide.

Alignment updates:
- Retitled the diagram as client-requirement mapped rather than only implementation-aligned.
- Removed low-value boundary formatting helpers such as room labels, opening-hour labels, time formatting, create-room example generation, package-history labels, and generic prompt helpers from the visible method lists.
- Removed private repository row-conversion helpers from the visible method lists. Repository classes still show their public CSV persistence contracts and `CsvRepository` composition.
- Restored dependency-injection `__init__()` rows for boundary, controller, service, repository, `AppContext`, and `FixedClock` classes because those signatures explain where private dependencies come from and how the composition root maps to implementation.
- Omitted entity constructors and non-DI helper constructors to reduce visual height without weakening architecture mapping.
- Kept `EquipmentBundle` because it is a real dataclass in `src/mssrb/entity/equipment.py`, and added notes clarifying it is one unlimited bundle with a fixed AUD 100 deposit, not inventory quantity management.
- Moved `CheckoutQuote` and `CancellationOutcome` into a `Transient DTOs` package, with a note that they are implemented in service modules, are not persisted, and are marked `<<Entity>>` only to stay within the course BCE stereotype set.
- Added a stereotype-scope explanation: service, repository, validator, and utility support classes are shown as technical `<<Controller>>` classes because Assessment 3 restricts stereotypes to `<<Boundary>>`, `<<Controller>>`, and `<<Entity>>`.
- Added an accessor/mutator explanation: Python entity/dataclass fields are accessed directly, so the diagram shows implemented derived properties and mutators rather than fabricated Java-style `get`/`set` methods.
- Changed `Room "1" o-- "1..*" OpeningHours` to composition.
- Changed `Booking "1" -- "0..1" Deposit` to composition for the booking-owned optional equipment-deposit hold.
- Preserved no-show strike and confirm-show correction behaviour because the current baseline explicitly includes no-show conduct strikes and rollback of the linked strike/ban.
- Stopped drawing module-level helpers such as `security.py` and `csv_utils.py` as class-like utility boxes; summarized them in a utility note instead.

Verification:
- PlantUML constructor sanity check passed for `@startuml`/`@enduml`, note/legend balance, allowed stereotypes, required constructor signatures, required composition links, and removed-helper checks.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 112 tests passed.
- PlantUML image rendering was not run because no local `plantuml` command is installed.

## 2026-05-12 Duplicate-Code Cancellation Alignment

Scope:
- Rechecked the detailed class diagram after centralising cancellation preview/commit calculations.

Alignment updates:
- Added `CancellationOutcome` as a transient calculation DTO used by `CancellationService`.
- Added `CancellationService._cancellation_outcome()` and `_held_deposit_for()` private methods.
- Added dependency links from `CancellationOutcome` to `Booking` and `Deposit`, and from `CancellationService` to the generated outcome.

Verification:
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests -p "test_cancellation_admin.py"` -> 27 tests passed.
- PlantUML rendering was not run because local PlantUML tooling remains unavailable.

## 2026-05-12 Admin Controller Dependency Alignment

Scope:
- Rechecked the detailed class diagram after the admin controller dependency self-check.

Alignment updates:
- `AdminController` now depends only on `AdminService`; the previous direct `AdminController --> RoomService` line was removed.
- `AdminService.list_rooms()` is now shown as the admin-facing room catalogue facade.
- The composition root now constructs `AdminController(admin_service)` and leaves `RoomService` behind the service layer for admin workflows.

Verification:
- `python -m unittest discover -s tests` -> 73 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- Static dependency audit confirmed `AdminController` has one constructor dependency.
- PlantUML rendering was not run because local PlantUML tooling remains unavailable.

## 2026-05-11 Low-Coupling Design Alignment

Scope:
- Rechecked the detailed class diagram after the low-coupling design refactor.

Alignment updates:
- `RoomController` now depends only on `RoomService`; `RoomRepository` access for room details is represented through `RoomService.room_details()`.
- `StudentController` no longer depends on `StrikeRepository`; strike and ban history is reached through `CancellationService` and `ConductService`.
- `BookingController` now exposes booking date, duration, window, and cancellable-booking facade methods used by `StudentMenu`.
- `AdminController` now exposes nearest-time booking ordering through `sorted_bookings()` so `AdminMenu` does not need `AdminService.clock`.
- `ConductService` is added as the focused service owner for late-cancellation strikes, booking bans, active-ban validation, lazy ban expiry, and strike-window counting.
- `BookingService` and `CancellationService` now depend on `ConductService` instead of handling strike/ban repository rules directly.

Verification:
- `python -m unittest discover -s tests` -> 73 tests passed during the refactor.
- `python -m compileall -q main.py src tests` -> passed during the refactor.
- PlantUML rendering was not run because local PlantUML tooling remains unavailable.

## 2026-05-03 Class Diagram Rubric Hardening Addendum

### Baseline Test Result

Command:

```powershell
python -m unittest discover -s tests
```

Result:

```text
Ran 54 tests
OK
```

Baseline Git status:

```text
## main...origin/main
```

No local file changes were reported before this rubric-hardening pass.
The final class-diagram check started from synced commit `1448f90` and kept the
same 54-test baseline.

### Code Inventory Summary

Boundary:
- `TerminalApp`
- `StudentMenu`
- `AdminMenu`
- `MenuRenderer`

Controller:
- `AuthController`
- `StudentController`
- `AdminController`
- `RoomController`
- `BookingController`
- `FundsController`

Service:
- `AuthService`
- `FundsService`
- `PackageService`
- `RoomService`
- `CheckoutService`
- `BookingService`
- `CancellationService`
- `AdminService`
- `SeedService`

Repository:
- `CsvRepository`
- `AccountRepository`
- `RoomRepository`
- `BookingRepository`
- `TransactionRepository`
- `PackageRepository`
- `PromoRepository`
- `DepositRepository`
- `StrikeRepository`

Entity:
- `Account`
- `Student`
- `Admin`
- `Room`
- `OpeningHours`
- `TimeSlot`
- `Booking`
- `Transaction`
- `PackagePurchase`
- `PromoCodeRedemption`
- `EquipmentBundle`
- `Deposit`
- `Strike`
- `BookingBan`
- `CheckoutQuote`
- `Role`
- `RoomType`
- `BookingStatus`
- `TransactionType`
- `DepositStatus`
- `StrikeType`
- `BanStatus`

Validator:
- `AccountValidator`
- `BookingValidator`
- `MoneyValidator`
- `RoomValidator`

Utility:
- `AppContext`
- `build_app_context`
- `Clock`
- `FixedClock`
- constants, CSV helpers, money helpers, security helpers, and exceptions

### Class Diagram Inventory Summary

`diagrams/detailed_class_diagram.plantuml` shows boundary/menu classes,
controllers, application wiring, services, repositories, validators, entities,
enums, utilities, and implementation-layer relationships. Before this pass it
was implementation-aligned but still used non-course stereotypes such as
`<<Service>>`, `<<Repository>>`, `<<Validator>>`, `<<ValueObject>>`,
`<<Application>>`, and `<<Utility>>`.

### Sequence Diagram Inventory Summary

`diagrams/detailed_sequence_diagram.plantuml` already matches the implemented
student room-search, checkout review, and final booking-confirmation flow. No
new code or sequence-flow change was introduced by this pass.

### Mismatch Table

| ID | Artefact | Mismatch | Code Evidence | Diagram Evidence | Decision | Action |
|----|----------|----------|---------------|------------------|----------|--------|
| C01 | Class diagram | Assessment-risky stereotypes were used for service, repository, validator, value-object, application, and utility classes. | The implementation has those packages, but the A3 task asks for `<<Entity>>`, `<<Boundary>>`, and `<<Controller>>` stereotypes. | Diagram used `<<Service>>`, `<<Repository>>`, `<<Validator>>`, `<<ValueObject>>`, `<<Application>>`, and `<<Utility>>`. | Update diagram to match code | Keep package names for implementation layers. Where a class is stereotyped, restrict it to the course BCE set. Implementation helpers that orchestrate, validate, persist, or wire use cases are shown as `<<Controller>>`. |
| C02 | Class diagram | Enum types were marked as entities, which can be read as domain objects rather than code enums. | `Role`, `RoomType`, `BookingStatus`, `TransactionType`, `DepositStatus`, `StrikeType`, and `BanStatus` are Python enums. | Diagram used enum stereotypes. | Update diagram to match code | Remove stereotypes from enum blocks while keeping entity classes stereotyped. |
| C03 | Class diagram | Forwarding controller/service methods used `*args` and `**kwargs`, which weakens formal-parameter marking. | `AdminController` and `AdminService` delegate to concrete room/check-out service methods. | Diagram listed `create_room(*args, **kwargs)`, `update_standard_equipment(*args, **kwargs)`, `update_opening_hours(*args, **kwargs)`, `delete_room(*args, **kwargs)`, and `check_out(*args, **kwargs)`. | Update diagram to match code | Replace forwarding signatures with the implemented business interface signatures and return types. |
| C04 | Class diagram | Public `register_with_role(...)` looked like supported role-based self-registration. | `AuthService.register_with_role()` exists only as an internal compatibility guard and rejects non-student registration; the UI exposes student registration and seeded/default admin setup only. | Diagram showed public `register_with_role(role: Role, *args, **kwargs)`. | Reject diagram idea as outdated/out of scope | Remove `register_with_role()` from the final class diagram and add an `AuthService` note clarifying no admin self-registration, password change, or password reset support. |
| C05 | Class diagram | `EquipmentBundle` could be misread as inventory quantity management. | `EquipmentBundle` is a real dataclass in `src/mssrb/entity/equipment.py`, but bookings persist `equipment_requested` and `deposit_id`; there is no stock or quantity repository. | Diagram showed `EquipmentBundle` as an entity-like class without enough scope clarification. | Update diagram to match code | Keep `EquipmentBundle` because it exists in code, but add notes on `Booking` and `EquipmentBundle` that the bundle is unlimited and not inventory-tracked. |
| C06 | Class diagram | Room type pricing/capacity rules were not visible enough. | `RoomType` and constants derive fixed rates, capacity ranges, minimum duration, and large-room advance rules. | Diagram only listed `SMALL`, `MEDIUM`, and `LARGE`. | Update diagram to match code | Add a `RoomType` note with fixed hourly rate, capacity range, minimum duration, large-room 24-hour advance rule, and non-editable price rule. |
| C07 | Class diagram | Some multiplicities mixed business constraints and CSV reference IDs as permanent associations. | Strikes/bans, package use, transactions, promo redemption, and deposits are linked mostly through CSV IDs and service rules. | Diagram included `Strike "3"`, many-to-many booking/transaction and package/booking associations, and a less precise promo multiplicity. | Update diagram to match code | Replace risky multiplicities with student-owned strike/ban associations, optional transaction `reference_id` dependencies, booking-to-promo `1` to `0..1`, and notes for the three-strike constraint and package-hour usage. |
| C08 | Class diagram | No-show handling and later show-correction must show conduct side effects clearly. | `AdminService.mark_no_show()` now applies no-show forfeiture/refund rules and creates a `NO_SHOW` strike; `AdminService.confirm_show()` reverts the booking status and conduct strike/ban. | Diagram must include `StrikeType.NO_SHOW`, `ConductService.record_no_show/revert_no_show`, and `AdminService.confirm_show`. | Update diagram to match code | Keep no-show financial handling in `AdminService`, show no-show strike/ban correction through `ConductService`, and note that financial audit rows remain append-only. |
| C09 | Class diagram | `CheckoutQuote` is a temporary calculation/result object, but the assessment text requires each class to use one of the three course stereotypes. | `CheckoutQuote` is a frozen dataclass in `checkout_service.py`; the module docstring states it does not write bookings, deduct balances, consume packages, or hold deposits. | Prior diagram left `CheckoutQuote` without a stereotype, which was semantically precise but risky against the rubric wording. | Update diagram to match code | Mark `CheckoutQuote` as `<<Entity>>` for the course stereotype rule and keep the note that it is a transient checkout review DTO with no persistence or mutation by itself. |
| C10 | Class diagram | Repository-to-`CsvRepository` composition did not show repositories with two CSV members. | `RoomRepository` has `rooms_csv` and `opening_csv`; `StrikeRepository` has `strikes_csv` and `bans_csv`; other repositories have one `csv`. | Diagram used unlabeled `Repository *-- CsvRepository` links for every repository. | Update diagram to match code | Add multiplicities and member labels: one CSV for normal repositories, two CSV helpers for room and strike repositories. |
| C11 | Code/class diagram | Admin wrapper methods in code still used `*args` and `**kwargs` while the class diagram showed formal business signatures. | `AdminController` and `AdminService` delegated to `RoomService`/`AdminService` with generic forwarding parameters. | Diagram showed formal parameters for `create_room`, `update_standard_equipment`, `update_opening_hours`, `delete_room`, and `check_out`. | Micro-tune code to match better diagram idea | Replace generic forwarding signatures with concrete parameters and return types without changing behaviour. |
| C12 | Class diagram | `FixedClock` attribute name did not match the implementation. | `FixedClock.__init__()` stores `self._fixed_now`. | Diagram showed `fixed_now`. | Update diagram to match code | Change the class diagram attribute to `-_fixed_now: datetime`. |

### Code Changes Allowed

Allowed Python code changes:
- `AdminController` and `AdminService` wrapper signatures may be micro-tuned
  from `*args`/`**kwargs` to concrete business parameters already enforced by
  underlying services. This improves diagram-code mapping without changing
  behaviour.

### Diagram Changes Planned

- Restrict used class stereotypes to `<<Boundary>>`, `<<Controller>>`, and
  `<<Entity>>`; keep package names to preserve service/repository/validator
  implementation structure.
- Remove enum stereotypes.
- Replace `*args`/`**kwargs` method signatures with formal business parameters.
- Remove `register_with_role()` from the class diagram and clarify supported
  registration/admin setup in a note.
- Mark `CheckoutQuote` with `<<Entity>>` for the course stereotype rule and
  keep the transient, side-effect-free checkout review DTO note.
- Clarify `EquipmentBundle`, `RoomType`, no-show strike scope, package-hour
  usage, and strike-ban constraints through notes.
- Revise transaction, promo, package-use, deposit, strike, and ban
  relationships to reflect CSV ID references and service-level constraints.
- Add precise `CsvRepository` composition multiplicities and labels.

### Risk Assessment

Low risk. This pass is primarily UML/documentation, with a small code signature
micro-tune that does not change behaviour. The main residual risk is marking
interpretation: helper implementation classes are shown as
`<<Controller>>` because the task wording asks for only the three BCE
stereotypes. `CheckoutQuote` is also shown as `<<Entity>>` for the same course
stereotype rule, with an explicit note that it is transient and not persisted.

### Final Alignment Result

Completed changes:
- Updated `diagrams/detailed_class_diagram.plantuml` to remove non-course
  stereotypes and stale forwarding/generic-registration signatures.
- Confirmed `EquipmentBundle` is a real code class and kept it with
  no-inventory scope notes.
- Marked `CheckoutQuote` as `<<Entity>>` for the course stereotype rule and
  kept the transient checkout review DTO note.
- Added notes for fixed room-type pricing, unlimited equipment bundle scope,
  no-show strike/confirm-show correction handling, package-hour usage, and
  the three-conduct-strike ban rule.
- Updated risky multiplicities so business constraints and optional CSV
  `reference_id` links are not drawn as permanent many-to-many ownership.
- Added exact `CsvRepository` composition multiplicities for repositories with
  one CSV helper and repositories with two CSV helpers.
- Micro-tuned `AdminController` and `AdminService` wrapper signatures to match
  the formal signatures shown in the class diagram.
- Corrected `FixedClock` attribute mapping to `_fixed_now`.
- Ran a mechanical class/method/attribute mapping check; it reported no missing
  classes or methods after the `FixedClock` correction.

Code changes made:
- `src/mssrb/controller/admin_controller.py`: added concrete method
  parameters/return types for admin room/check-out wrappers.
- `src/mssrb/service/admin_service.py`: added concrete method parameters/return
  types for delegated admin room wrappers.

Verification after changes:
- `python -m unittest discover -s tests` -> 54 tests passed.
- `git diff --check` returned no whitespace errors; Git printed normal Windows
  LF-to-CRLF warnings.
- Local `plantuml` command was not available, so image rendering was not
  performed.

## 2026-05-03 Full Diagram Resync

### Baseline Test Result

Command:

```powershell
python -m unittest discover -s tests
```

Result:

```text
Ran 54 tests in 1.056s
OK
```

Baseline Git status:

```text
## main...origin/main
```

No local file changes were reported before this resync.

### Code Inventory Summary

Boundary:
- `TerminalApp`
- `StudentMenu`
- `AdminMenu`
- `MenuRenderer`
- Parser helpers in `menu_renderer.py`, including back-command handling and dual date-format parsing

Controller:
- `AuthController`
- `StudentController`
- `AdminController`
- `RoomController`
- `BookingController`
- `FundsController`

Service:
- `AuthService`
- `FundsService`
- `PackageService`
- `RoomService`
- `CheckoutService`
- `CheckoutQuote`
- `BookingService`
- `CancellationService`
- `AdminService`
- `SeedService`

Repository:
- `CsvRepository`
- `AccountRepository`
- `RoomRepository`
- `BookingRepository`
- `TransactionRepository`
- `PackageRepository`
- `PromoRepository`
- `DepositRepository`
- `StrikeRepository`

Entity:
- `Account`
- `Student`
- `Admin`
- `Room`
- `OpeningHours`
- `TimeSlot`
- `Booking`
- `Transaction`
- `PackagePurchase`
- `PromoCodeRedemption`
- `EquipmentBundle`
- `Deposit`
- `Strike`
- `BookingBan`
- `Role`
- `RoomType`
- `BookingStatus`
- `TransactionType`
- `DepositStatus`
- `StrikeType`
- `BanStatus`

Validator:
- `AccountValidator`
- `BookingValidator`
- `MoneyValidator`
- `RoomValidator`

Utility:
- `AppContext`
- `build_app_context`
- `Clock`
- `FixedClock`
- constants, CSV helpers, money helpers, security helpers, and exceptions

### Class Diagram Inventory Summary

Current `diagrams/detailed_class_diagram.plantuml` shows the implementation
layers, entities, validators, repositories, services, controllers, boundary
classes, and utility time classes. It already reflects the prior UX repair
addenda, but the boundary sections need another small refresh for the current
student/admin helper methods.

### Sequence Diagram Inventory Summary

Current `diagrams/detailed_sequence_diagram.plantuml` shows the student
room-search, checkout review, and final booking confirmation flow. The flow
already includes room search, availability checks, quote creation, final
availability recheck, package/funds/deposit/promo/transaction writes, and
booking persistence. It needs to add the now-implemented local booking-input
validation and "Modify booking request" retry branch.

### Mismatch Table

| ID | Artefact | Mismatch | Code Evidence | Diagram Evidence | Decision | Action |
|----|----------|----------|---------------|------------------|----------|--------|
| B01 | Class diagram | `TerminalApp` omits current public-menu helper methods used by registration/search UX. | `TerminalApp` has `_parse_required_text`, `_collect_room_filters`, `_prompt_filter_value`. | Class diagram only lists selected registration parsers and `_browse_rooms`. | Update diagram to match code | Add the important current terminal helper methods. |
| B02 | Class diagram | `StudentMenu` omits important current booking/cancellation helper methods. | Code has `_search_rooms`, `_collect_room_filters`, `_collect_booking_request`, `_parse_booking_duration`, `_print_checkout_review`, `_cancellable_bookings`, `_print_numbered_bookings`, `_print_cancellation_review`, `_room_label`, `_format_opening_hours`. | Diagram lists only a subset. | Update diagram to match code | Add helpers that represent current UX/control flow without listing every print formatter. |
| B03 | Class diagram | `AdminMenu` omits parser/review helpers now covered by tests. | Code has `_print_room_options`, `_print_booking_options`, `_print_booking_review`, `_parse_room_type`, `_parse_capacity_for_type`, `_parse_time`, `_parse_non_negative_money`. | Diagram lists selection helpers but not the tested parser/review helpers. | Update diagram to match code | Add relevant admin helper methods for numbered selection, review, and validation. |
| B04 | Sequence diagram | Checkout review does not show the implemented "Modify booking request" branch. | `StudentMenu._booking_request_for_room` offers "Modify booking request", "Cancel booking request", "Confirm checkout". | Sequence only has cancel/confirm after quote. | Update diagram to match code | Add modify branch and retry loop around request collection/checkout preparation. |
| B05 | Sequence diagram | Boundary-level booking input validation is missing. | `StudentMenu._collect_booking_request` parses date/time, calls `_parse_booking_duration`, and pre-checks `BookingValidator.validate_booking_window`. | Sequence starts from `TimeSlot` creation then service validation. | Update diagram to match code | Add local parser/window validation before `prepare_checkout`, while retaining service validation. |
| B06 | Sequence diagram | Error handling after checkout preparation/final confirmation is missing the implemented modify/back options. | Code catches `MSSRBError`, then offers "Modify booking request" or "Back to room list". | Sequence sends error directly to UI. | Update diagram to match code | Add retry/back fragments after validation/funds/final conflict errors. |
| B07 | Documentation | Existing audit baseline is stale. | Current suite has 54 tests. | Earlier audit baseline records 37 tests plus older addenda. | Update diagram to match code | Add this current audit section and final result. |

### Code Changes Allowed

No Python code changes are planned. The implementation passes the current 54
test suite, and the drift is limited to UML and documentation.

### Diagram Changes Planned

- Add missing important boundary helper methods to the class diagram.
- Add local booking input validation, checkout modify/retry, and final-error
  retry/back branches to the sequence diagram.
- Keep unsupported features out of the diagrams as supported flows.
- Keep the detailed sequence scenario focused on student room search and
  checkout confirmation because it remains the main implemented booking flow.

### Risk Assessment

Low risk. Planned changes are diagram and documentation only.

### Final Alignment Result

Completed changes:
- Updated `diagrams/detailed_class_diagram.plantuml` with current `TerminalApp`, `StudentMenu`, and `AdminMenu` helper methods that are relevant to implemented terminal flows and tested validation behaviour.
- Updated `diagrams/detailed_sequence_diagram.plantuml` to show local booking input parsing, local booking-window validation, checkout modification retry, and retry/back handling after checkout preparation or final confirmation errors.
- Updated `docs/TRACEABILITY_MATRIX.md`, `docs/CODEX_REVIEW.md`, and `docs/AGENT_HANDOFF.md` for this diagram resync.

Code changes made:
- None.

Verification after changes:
- Sequence fragment balance check: no unclosed `alt`/`opt`/`loop` fragments.
- `git diff --check` returned no whitespace errors; Git printed normal Windows LF-to-CRLF warnings.
- Unit tests after diagram/docs resync: `python -m unittest discover -s tests` -> 54 tests passed.
- Local `plantuml` command was not available, so image rendering was not performed.

## 2026-04-29 Registration Validation Addendum

Registration validation added central student ID helpers and terminal
field-level parsing helpers. The class diagram was updated to include:

- `TerminalApp._parse_new_student_id`.
- `TerminalApp._parse_new_student_email`.
- `TerminalApp._parse_registration_password`.
- `AccountValidator.normalize_student_id`.
- `AccountValidator.validate_student_id`.

No sequence diagram update was required because the registration flow is not the
focus of the detailed checkout sequence diagram.

Verification after the registration validation update:

```text
Ran 51 tests
OK
```

## 2026-04-29 Admin UX Polish Addendum

The second admin UX polish added create-room guidance helpers and a checked-in
demo booking for admin check-out testing. The class diagram was updated to add
`AdminMenu._print_create_room_guide` and `AdminMenu._create_room_example_lines`.

No sequence diagram change was required because booking checkout and service
rules were not changed.

Verification after the admin UX polish:

```text
Ran 49 tests
OK
```

## 2026-04-29 Admin UX Repair Addendum

The admin terminal UX repair added boundary helper methods after the previous
UX repair pass. The class diagram was updated to include:

- `AdminMenu._select_room` for numbered room choices.
- `AdminMenu._select_booking` and `_sorted_bookings` for numbered booking choices ordered nearest to farthest from the current clock.
- `AdminMenu._collect_room_details` and `_collect_opening_times` for create-room and opening-hours retry/back prompts.
- `StudentMenu._package_usage_label` for readable package history labels that do not expose internal CSV package IDs.

No new service-layer business rule or CSV schema was added, so the existing
student checkout sequence diagram remains unchanged for this slice.

Verification after the admin UX repair:

```text
Ran 47 tests
OK
```

## 2026-04-29 UX Repair Addendum

The terminal UX repair changed Python behaviour after the original diagram-code
alignment pass. The class and sequence diagrams were updated again to reflect:

- `MenuRenderer` retry/back helpers.
- `StudentMenu` numbered room browsing, room details, and booking entry points.
- `AccountValidator.normalize_phone` / `validate_phone`.
- `BookingController.preview_cancellation` and `CancellationService.preview_cancellation`.
- The sequence diagram's numbered room selection and local retry/back fragment.

Verification after the UX repair:

```text
Ran 43 tests
OK
```

## Baseline Test Result

Command:

```powershell
python -m unittest discover -s tests
```

Result:

```text
Ran 37 tests in 0.545s
OK
```

Baseline Git status:

```text
## main...origin/main
```

No local file changes were reported before this alignment pass.

## Code Inventory Summary

Boundary:
- `TerminalApp`
- `StudentMenu`
- `AdminMenu`
- `MenuRenderer`
- Parser helpers in `menu_renderer.py`

Controller:
- `AuthController`
- `StudentController`
- `AdminController`
- `RoomController`
- `BookingController`
- `FundsController`

Service:
- `AuthService`
- `FundsService`
- `PackageService`
- `RoomService`
- `CheckoutService`
- `CheckoutQuote`
- `BookingService`
- `CancellationService`
- `AdminService`
- `SeedService`

Repository:
- `CsvRepository`
- `AccountRepository`
- `RoomRepository`
- `BookingRepository`
- `TransactionRepository`
- `PackageRepository`
- `PromoRepository`
- `DepositRepository`
- `StrikeRepository`

Entity:
- `Account`
- `Student`
- `Admin`
- `Room`
- `OpeningHours`
- `TimeSlot`
- `Booking`
- `Transaction`
- `PackagePurchase`
- `PromoCodeRedemption`
- `EquipmentBundle`
- `Deposit`
- `Strike`
- `BookingBan`
- `Role`
- `RoomType`
- `BookingStatus`
- `TransactionType`
- `DepositStatus`
- `StrikeType`
- `BanStatus`

Validator:
- `AccountValidator`
- `BookingValidator`
- `MoneyValidator`
- `RoomValidator`

Utility:
- `AppContext`
- `build_app_context`
- `Clock`
- `FixedClock`
- constants, CSV helpers, money helpers, security helpers, and exceptions

## Class Diagram Inventory Summary

Classes currently shown in `diagrams/detailed_class_diagram.plantuml`:
- Boundary: `TerminalApp`, `StudentMenu`, `AdminMenu`, `MenuRenderer`
- Controllers: `AuthController`, `StudentController`, `AdminController`, `RoomController`, `BookingController`, `FundsController`, `AppContext`
- Services and validators, but currently with controller stereotypes: `AuthService`, `FundsService`, `PackageService`, `RoomService`, `CheckoutService`, `BookingService`, `CancellationService`, `AdminService`, `SeedService`, `AccountValidator`, `BookingValidator`, `MoneyValidator`, `RoomValidator`
- Repositories, but currently with entity stereotypes: `CsvRepository`, `AccountRepository`, `RoomRepository`, `BookingRepository`, `TransactionRepository`, `PackageRepository`, `PromoRepository`, `DepositRepository`, `StrikeRepository`
- Entities and enums: `Account`, `Student`, `Admin`, `Room`, `OpeningHours`, `TimeSlot`, `Booking`, `Transaction`, `PackagePurchase`, `PromoCodeRedemption`, `EquipmentBundle`, `Deposit`, `Strike`, `BookingBan`, `CheckoutQuote`, `Clock`, `FixedClock`, `Role`, `RoomType`, `BookingStatus`, `TransactionType`, `DepositStatus`, `StrikeType`, `BanStatus`

## Sequence Diagram Inventory Summary

Lifelines currently shown in `diagrams/detailed_sequence_diagram.plantuml`:
- `Student`
- `StudentMenu`
- `BookingController`
- `BookingService`
- `RoomService`
- `CheckoutService`
- `FundsService`
- `PackageService`
- `BookingRepository`
- `AccountRepository`
- `PackageRepository`
- `DepositRepository`
- `TimeSlot`
- `CheckoutQuote`
- `Booking`

Main messages currently shown:
- Student enters room/date/time/duration/payment options.
- `StudentMenu` creates `TimeSlot`.
- `StudentMenu` calls `BookingController.prepare_checkout`.
- `BookingService` gets student and room, validates rules and availability, optionally checks package and promo, and calls `CheckoutService.calculate_quote`.
- Checkout returns quote or validation/funds error.
- Student confirms checkout.
- `BookingService.confirm_booking` re-runs checkout, optionally consumes package hours, debits room payment and equipment deposit, saves deposit and booking, and returns confirmation.

Current fragments:
- Invalid/rule failure.
- Room conflict/duplicate/student overlap/opening-hours failure.
- Package requested.
- Promo entered.
- Insufficient funds.
- Student cancels, modifies, or confirms checkout.
- Final conflict.
- Package hours applied.
- Equipment bundle requested.

## Mismatch Table

| ID | Artefact | Mismatch | Code Evidence | Diagram Evidence | Decision | Action |
|----|----------|----------|---------------|------------------|----------|--------|
| A01 | Class diagram | Service classes use `<<Controller>>` stereotype. | Services live under `src/mssrb/service/`. | `AuthService`, `BookingService`, and related classes are marked `<<Controller>>`. | Update diagram to match code | Change service stereotypes to `<<Service>>`. |
| A02 | Class diagram | Validators use `<<Controller>>` stereotype. | Validators live under `src/mssrb/validator/`. | `AccountValidator`, `BookingValidator`, `MoneyValidator`, and `RoomValidator` are marked `<<Controller>>`. | Update diagram to match code | Change validator stereotypes to `<<Validator>>`. |
| A03 | Class diagram | Repositories use `<<Entity>>` stereotype. | Repositories live under `src/mssrb/repository/` and wrap CSV persistence. | Repository classes are marked `<<Entity>>`. | Update diagram to match code | Change repository stereotypes to `<<Repository>>`. |
| A04 | Class diagram | Utility and wiring classes are shown as controller/entity. | `AppContext` is app composition context; `Clock` and `FixedClock` are utility time sources. | `AppContext <<Controller>>`, `Clock <<Entity>>`, `FixedClock <<Entity>>`. | Update diagram to match code | Move/mark as `<<Application>>` or `<<Utility>>`. |
| A05 | Class diagram | Several labels preserve older design names instead of implementation names. | Code classes are `Role`, `PackagePurchase`, and `Deposit`. | Diagram labels or aliases `AccountRole`, `Package`, and `EquipmentDeposit`. | Update diagram to match code | Use actual implementation class names and keep notes only where useful. |
| A06 | Class diagram | Derived values are not clearly marked. | `Room.hourly_rate`, `TimeSlot.start_datetime`, `TimeSlot.end_datetime`, and `TimeSlot.end_time` are properties. | Shown like stored attributes. | Update diagram to match code | Mark derived properties with `/`. |
| A07 | Class diagram | Nullable timestamp fields are too broad. | `Booking.check_in_at`, `Booking.check_out_at`, and `Deposit.refunded_at` are `datetime | None`. | Shown as `datetime`. | Update diagram to match code | Correct optional types. |
| A08 | Class diagram | Unsupported guard methods are shown like supported use cases. | `AuthService.change_password/reset_password` and `RoomService.update_room_price/manage_equipment_quantity` only raise `UnsupportedFeatureError`. | Methods are listed as normal service operations. | Reject diagram idea as outdated/out of scope | Remove from primary method lists and document unsupported scope in legend/note. |
| A09 | Class diagram | Package return types use stale `Package`. | Code returns `PackagePurchase`. | Controllers, services, and repositories list `Package`. | Update diagram to match code | Replace with `PackagePurchase`. |
| A10 | Sequence diagram | Search/list matching room flow is missing before checkout. | `StudentMenu._browse_rooms`, `RoomController.search_rooms`, and `RoomService.search_rooms` implement room search and calculated availability. | Diagram starts directly with room/date/time entry for checkout. | Update diagram to match code | Add `RoomController`, `RoomRepository`, and search/availability messages before room selection. |
| A11 | Sequence diagram | Package availability is shown only when package is requested. | `BookingService.prepare_checkout` always calls `PackageService.available_hours(...)` before `CheckoutService.calculate_quote`. | Wrapped in `opt package requested`. | Update diagram to match code | Show `available_hours` in normal quote flow; keep package consumption optional during confirmation. |
| A12 | Sequence diagram | Promo repository and promo redemption transaction are missing. | `_is_promo_eligible` uses `PromoRepository`; `confirm_booking` saves a redemption and records a promo transaction. | No `PromoRepository` or final promo redemption lifeline. | Update diagram to match code | Add `PromoRepository` and promo redemption/transaction messages. |
| A13 | Sequence diagram | Transaction persistence is abstracted away too much. | `FundsService.debit/credit/record_transaction` updates `AccountRepository` and writes `TransactionRepository` rows. | Diagram returns payment transaction without `TransactionRepository`. | Update diagram to match code | Add `TransactionRepository` and account save/add transaction messages on final payment paths. |
| A14 | Sequence diagram | Checkout review shows a modify branch not implemented by UI. | `StudentMenu._make_booking` asks only whether to confirm now. A negative answer cancels checkout and returns to menu flow. | Diagram has `student modifies details`. | Update diagram to match code | Remove modify branch. |
| A15 | Sequence diagram | Required error alternatives are too coarse. | Validators/services distinguish invalid duration/window/advance, ban/limit, opening-hours failure, room conflict, student overlap, duplicate, insufficient funds, and final conflict. | Broad invalid and conflict labels. | Update diagram to match code | Expand fragment labels to implemented failure categories while keeping the diagram readable. |

## Code Changes Allowed

No code changes are planned for this alignment pass.

The implementation already exposes the required booking checkout, room search, fixed-pricing guard, package, promo, deposit, and final availability recheck behaviour. The mismatches found are diagram/documentation drift rather than implementation defects. Large refactors and behaviour changes are rejected for this phase.

## Diagram Changes Planned

- Rework class diagram stereotypes to match implementation layers: `<<Boundary>>`, `<<Controller>>`, `<<Service>>`, `<<Repository>>`, `<<Validator>>`, `<<Entity>>`, `<<Utility>>`, and `<<Application>>`.
- Replace stale labels and return types: `AccountRole` to `Role`, `Package` to `PackagePurchase`, and `EquipmentDeposit` to `Deposit`.
- Remove unsupported password/price/equipment-quantity guard methods from primary method lists and document them as out of scope.
- Correct optional field and derived-property notation.
- Tighten repository, service, and controller method signatures to match current code.
- Rebuild the sequence diagram around the implemented room search plus checkout confirmation flow.
- Add missing lifelines: `RoomController`, `RoomRepository`, `PromoRepository`, `TransactionRepository`, and key entity returns such as `Room`, `Student`, `Transaction`, `PromoCodeRedemption`, and `Deposit`.
- Expand `alt`/`opt` fragments for implemented validation, availability, package, promo, equipment deposit, insufficient funds, and final availability recheck paths.
- Remove the unimplemented checkout modification branch.

## Risk Assessment

Low risk.

Planned changes are PlantUML and documentation alignment only. No Python business logic, CSV schema, seed data, menu flow, or tests are planned to change.

## Final Alignment Result

Completed changes:
- Updated `diagrams/detailed_class_diagram.plantuml` to use implementation-aligned stereotypes for boundary, controller, service, repository, validator, entity, application, utility, and value-object classes.
- Replaced stale UML aliases with implementation names: `Role`, `PackagePurchase`, and `Deposit`.
- Corrected optional and derived attributes such as `Booking.check_in_at`, `Booking.check_out_at`, `Deposit.refunded_at`, `Room./hourly_rate`, and `TimeSlot` derived datetime/time properties.
- Removed unsupported password reset/change, admin price edit, and equipment quantity methods from the main class method lists so the diagram does not present them as supported features.
- Updated `diagrams/detailed_sequence_diagram.plantuml` to show the implemented room search path, checkout preparation, final availability recheck, package-hour handling, internal funds writes, equipment deposit persistence, booking persistence, promo redemption, and transaction records.
- Removed the old sequence branch where the student modifies checkout details, because the terminal boundary currently supports confirm-or-cancel only.
- Updated `docs/TRACEABILITY_MATRIX.md`, `docs/AGENT_HANDOFF.md`, and `docs/CODEX_REVIEW.md` to record the alignment.

Code changes made:
- None.

Rejected diagram ideas:
- Treating unsupported guard methods as normal use cases.
- Preserving historical labels such as `AccountRole`, `Package`, or `EquipmentDeposit` when the implementation uses `Role`, `PackagePurchase`, and `Deposit`.
- Showing a checkout modification branch that is not present in `StudentMenu._make_booking`.

Verification after changes:
- Sequence fragment balance was checked with a small local parser: no unclosed `alt`/`opt`/`loop` fragments.
- Local PlantUML command/jar was not available, so image rendering was not performed.
- Unit tests after diagram/docs alignment: `python -m unittest discover -s tests` -> 37 tests passed.
