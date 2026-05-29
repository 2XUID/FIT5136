# Detailed Sequence Diagram HD Audit

Audit date: 2026-05-18

Target: `diagrams/detailed_sequence_diagram.plantuml`

Selected scenario: A2 Use Case Scenario B, "Book Available Room", implemented as student room search, checkout review, and final booking confirmation.

## 1. Executive Verdict

- Overall readiness before repair: Distinction-safe but not Absolute HD-safe.
- Overall readiness after repair: Absolute HD-safe at PlantUML source level.
- Biggest pre-repair risk: the boundary appeared to call `BookingValidator` directly, several error paths used `opt` fragments that implied the sequence could continue after a validation failure, and the commit phase underrepresented transaction/deposit/promo persistence details.
- Selected sequence appropriateness: appropriate; it is a coherent end-to-end booking flow derived from A2 Scenario B.
- Implementation mapping: strong after repair. The revised diagram follows `StudentMenu -> BookingController/RoomController -> services -> repositories`, including the field-level retry order and final confirmation write order.
- Class diagram mapping: strong after repair. Lifeline names and called operations now match the current detailed class diagram and implementation.

## 2. Evidence Base Used

Reviewed:
- `diagrams/detailed_sequence_diagram.plantuml`
- `diagrams/detailed_class_diagram.plantuml`
- `docs/REQUIREMENTS_BASELINE.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/DIAGRAM_CODE_ALIGNMENT_AUDIT.md`
- `src/mssrb/boundary/student_menu.py`
- `src/mssrb/controller/room_controller.py`
- `src/mssrb/controller/booking_controller.py`
- `src/mssrb/service/room_service.py`
- `src/mssrb/service/booking_service.py`
- `src/mssrb/service/checkout_service.py`
- `src/mssrb/service/funds_service.py`
- `src/mssrb/service/package_service.py`
- `src/mssrb/service/conduct_service.py`
- `src/mssrb/validator/booking_validator.py`
- booking, account, room, package, promo, deposit, transaction, and strike repositories
- A3 Part A task text extracted from the PDF
- A3 final sequence-diagram rubric extracted from the PDF
- A2 PDF text around Scenario B, "Book Available Room"

Missing or limited evidence:
- The A2 initial sequence diagram itself appears to be embedded as a Lucid image/link in the PDF, so the text scenario, not the image geometry, was used as the A2 source.
- PNG rendering is intentionally not part of the final verification because the requested deliverable is the PlantUML source file.

## 3. Rubric-Based Score

| Criterion | Current assessment | HD requirement | Gap | Priority |
| --- | --- | --- | --- | --- |
| Actors & Objects Identification | Absolute HD-safe at source level | All required actors/objects correctly identified | None found | Low |
| Messages between Objects | Absolute HD-safe at source level | Correct, clear, operation-aligned messages | Final `prepare_checkout` recheck is summarized instead of duplicated to keep source readable | Low |
| Sequence Flow & Lifelines | Absolute HD-safe at source level | Accurate flow and aligned lifelines | None found in source | Low |
| Control Structures | Absolute HD-safe at source level | Correct loops, conditionals, alternative flows | Dense but necessary for a full booking checkout slice | Low |
| Mapping to Architecture | Absolute HD-safe at source level | Accurate system architecture mapping | None found after repair | Low |

## 4. Full Element Audit

### 4.1 Actor audit

| Actor | Verdict | Evidence | Fix |
| --- | --- | --- | --- |
| Student | Correct | Only legitimate external initiator for A2 booking scenario; matches `Role.STUDENT` | Kept |

No unsupported actor was present or added. No database, payment provider, bank, email server, room owner, staff, or equipment manager actor is shown.

### 4.2 Object/lifeline audit

| Lifeline group | Verdict | Evidence | Fix |
| --- | --- | --- | --- |
| `studentMenu: StudentMenu` | Correct | `StudentMenu._room_browser`, `_booking_request_for_room`, `_collect_booking_request` | Relabelled as object instance |
| `roomController`, `bookingController` | Correct | Controllers expose `search_rooms`, `room_details`, `prepare_checkout`, `confirm_booking`, validation facades | Kept and relabelled |
| Services | Correct | Booking, room, checkout, conduct, funds, package services exist and own business rules | Grouped under services |
| `bookingValidator` | Correct after repair | Called through service/controller facades, not directly by UI | Added as service-side collaborator |
| Repositories | Correct | CSV-backed repository classes exist; no active CSV file actor shown | Relabelled as repository instances |
| `CheckoutQuote`, `Booking`, `Deposit`, `PromoCodeRedemption`, `Transaction`, `TimeSlot` | Correct | Implemented DTO/entities used in checkout/commit path | Kept as entity/DTO lifelines |

### 4.3 Message audit

| Message area | Pre-repair problem | Evidence | Repair | HD risk now |
| --- | --- | --- | --- | --- |
| Student account identifier | Used `student_id`, which can be confused with Monash student ID | Code uses `student_account_id`; `Student.student_id` is separate | Replaced with `student_account_id` | Low |
| Local booking validation | UI implied direct `BookingValidator.validate_booking_window` call | Code calls `BookingController.validate_*`, then service/validator | Inserted controller validation facades | Low |
| Room details | Controller returned details directly | Code delegates to `RoomService.room_details()` and repositories | Added service and repository messages | Low |
| Package ineligibility | `opt` branch could continue after error | Code raises `ValidationError` | Replaced with `alt` success/failure branches | Low |
| Promo/package conflict | `opt` branch could continue after error | Code raises before quote | Replaced with `alt` success/failure branches | Low |
| Package apply return | Showed tuple return from `apply_usages` | Code returns `None` | Corrected to `None` | Low |
| Field-level retry order | Pre-repair loop compressed date/time/duration validation | `StudentMenu._collect_booking_request()` validates date, start-time window, duration, then full slot | Reordered the loop into nested alternatives matching the terminal flow | Low |
| Final confirmation | Focused only on room becoming unavailable | Code re-runs complete `prepare_checkout` | Added final recheck covering eligibility, availability, package, promo, quote, and funds | Low |
| Mutation ordering | Mostly correct | Code mutates package, funds, deposit, booking, promo after final recheck | Preserved and made explicit, including transaction entity creation and repository saves | Low |

### 4.4 Activation audit

The old diagram used manual `activate`/`deactivate` blocks inside nested alternatives, making static activation balance hard to verify and visually risky. The revised diagram uses `autoactivate on`, so PlantUML derives activation boxes consistently from synchronous calls and returns.

### 4.5 Control structure audit

| Fragment | Verdict | Reason |
| --- | --- | --- |
| Room search loop | Correct | Iterates candidate rooms and active bookings only when a slot is supplied |
| Booking request loop | Correct | Models terminal retry/back collection |
| Validation alternatives | Correct after repair | Error branches stop the current path; success branches continue |
| Checkout review alternatives | Correct | Modify, cancel, and confirm are mutually exclusive |
| Confirmation commit options | Correct | Package, room payment, equipment deposit, and promo redemption are optional side effects after final recheck |

### 4.6 Architecture/package audit

The revised diagram uses layer boxes for Boundary, Controllers, Services and Validators, CSV-backed Repositories, and Entities/DTOs. Dependency direction is now defensible:

`Student -> StudentMenu -> Controller -> Service/Validator -> Repository/Entity`.

No boundary-to-repository or boundary-to-validator shortcut remains.

### 4.7 Business-rule audit

| Rule | Represented? | Evidence |
| --- | --- | --- |
| Future booking and 21-day horizon | Yes | `validate_booking_date`, `validate_booking_window` |
| 0.5-hour increment and room minimum duration | Yes | `validate_booking_duration`, `BookingValidator.validate_duration` |
| Medium/large advance notice | Yes | `validate_booking_window` |
| Opening hours | Yes | `RoomService.validate_available`, `list_opening_hours` |
| No conflict, overlap, duplicate | Yes | `BookingRepo.list_bookings` under availability branch |
| Fewer than 3 active future bookings | Yes | `BookingRepo.list_bookings` eligibility branch |
| Active ban | Yes | `ConductService.validate_booking_allowed`, `StrikeRepo.list_bans_for_student` |
| Package small-room eligibility | Yes | package alternatives |
| `NEWBIE20` eligibility and package conflict | Yes | promo/package alternatives and promo history checks |
| Sufficient internal balance | Yes | `student.balance < quote.total_due` branch |
| Equipment deposit | Yes | `EQUIPMENT_DEPOSIT_HOLD`, `Deposit`, `DepositRepo` |
| No mutation before confirmation | Yes | checkout review and final recheck note |
| Atomic commit after confirmation | Mostly | Ordered CSV writes are shown; real code does not implement rollback transaction semantics |
| Transaction recording | Yes | package, room payment, deposit hold, promo discount transactions |

### 4.8 State-transition audit

| State item | Expected transition | Current diagram status |
| --- | --- | --- |
| Booking row | Created only after final confirmation | Correct |
| Room slot availability | Becomes unavailable after booking save | Correct by persisted booking conflict model |
| Student balance | Debited only after final recheck | Correct |
| Package hours | Applied only after final recheck | Correct |
| Equipment deposit | Held and saved only if requested after final recheck | Correct |
| Promo redemption | Recorded only after saved booking exists | Correct |
| Transaction history | Appended for financial/audit events | Correct; transaction ID creation, transaction object creation, and repository append are visible |

### 4.9 Code mapping audit

| Diagram element | Code element | Match? | Issue | Action |
| --- | --- | --- | --- | --- |
| `StudentMenu` room/booking flow | `student_menu.py` lines around `_room_browser`, `_booking_request_for_room`, `_collect_booking_request` | Yes | None after repair | Keep |
| `RoomController.search_rooms` | `room_controller.py` | Yes | Old `student_id` label | Fixed |
| `BookingController.validate_*` | `booking_controller.py` | Yes | Missing before repair | Added |
| `BookingService.prepare_checkout` | `booking_service.py` | Yes | Old control structures implied continuation after errors | Fixed |
| `BookingService.confirm_booking` | `booking_service.py` | Yes | Final recheck and commit details under-specified | Fixed |
| `PackageService.apply_usages` | `package_service.py` | Yes | Old return value wrong | Fixed |
| Repository calls | repository classes | Yes | CSV files not shown as intelligent actors | Kept repository-only |

### 4.10 Detailed Class Diagram cross-check

| Sequence item | Class diagram item | Match? | Fix |
| --- | --- | --- | --- |
| `StudentMenu` | Boundary class exists | Yes | Object-instance label added |
| `RoomController`, `BookingController` | Controller classes and operations exist | Yes | Validation facade calls added |
| `RoomService`, `BookingService`, `CheckoutService`, `ConductService`, `FundsService`, `PackageService` | Service classes shown as technical controllers under BCE rule | Yes | Layer box added |
| `BookingValidator` | Validator class and methods exist | Yes | Added as validator lifeline |
| Repositories | Repository package/classes exist | Yes | Instance labels added |
| `CheckoutQuote`, `PackageUsage`, `Booking`, `Deposit`, `PromoCodeRedemption`, `Transaction`, `TimeSlot` | Entity/DTO classes exist | Yes | Instance labels added |

## 5. Critical Issues

| Severity | Issue | Evidence | Consequence | Exact fix |
| --- | --- | --- | --- | --- |
| Critical | UI appeared to call booking validator directly | Old sequence line showed `UI -> UI: BookingValidator.validate_booking_window` | Boundary looked like it owned business validation | Route through `BookingController.validate_*` |
| High | `student_id` label was ambiguous/wrong | Code uses `student_account_id`; student ID is a separate domain field | Could imply wrong identifier is passed to repositories | Rename all message parameters to `student_account_id` |
| High | Error `opt` fragments could continue to quote/commit | Old package and promo conflict fragments used `opt` | Sequence could imply invalid checkout still proceeds | Convert to `alt` failure/success branches |
| High | Final confirmation recheck was too narrow | Code reruns full `prepare_checkout` | Last-minute funds/ban/promo/package failures underrepresented | Add full final recheck reference |
| Medium | Lifelines were class labels rather than object instances | Old labels were `StudentMenu`, `BookingService`, etc. | UML object notation weakness | Use `studentMenu: StudentMenu` style |
| Medium | Manual activation blocks were visually risky in alternatives | Deactivate calls existed in multiple branches | Potential confusing render | Use `autoactivate on` |
| Medium | `apply_usages` return shown incorrectly | Code returns `None` | Code/class mismatch | Correct return |
| Medium | Transaction persistence was too compressed | `FundsService.record_transaction()` creates a `Transaction` and appends through `TransactionRepository` | Transaction audit trail looked less explicit than HD marking expects | Added `Transaction` lifeline and transaction repository messages |

## 6. Required Corrections

- DELETE: Direct-looking UI ownership of `BookingValidator`.
- ADD: `BookingController.validate_booking_date`, `validate_booking_duration`, and `validate_booking_window` calls.
- REPLACE WITH: service-side `BookingValidator` calls reached through `BookingService`.
- REASON: Boundary must not own business rules.
- HD IMPACT: Critical improvement for architecture mapping.

- DELETE: `student_id` in sequence messages.
- REPLACE WITH: `student_account_id`.
- REASON: Implementation distinguishes account ID from Monash student ID.
- HD IMPACT: High improvement for method/parameter correctness.

- DELETE: `opt` fragments for package/promo errors that should stop checkout.
- REPLACE WITH: `alt` failure/success branches.
- REASON: Validation failures raise and return to the UI retry path.
- HD IMPACT: High improvement for control-structure correctness.

- ADD: Final `prepare_checkout(...)` recheck reference before any mutation.
- REASON: Code repeats all checkout validation before CSV writes.
- HD IMPACT: High improvement for no-premature-mutation rule.

- ADD: `transaction:Transaction` lifeline and explicit transaction repository calls in package, booking payment, equipment deposit, and promo branches.
- REASON: The requirements and rubric expect clear transaction-history persistence after successful confirmation.
- HD IMPACT: Medium/high improvement for state-transition and implementation-mapping evidence.

## 7. Revised HD-Safe PlantUML

See the updated source file:

`diagrams/detailed_sequence_diagram.plantuml`

The revised PlantUML was patched in place rather than duplicated here to avoid two divergent diagram sources.

## 8. Final HD Checklist

| Check | Status |
| --- | --- |
| Exactly one external actor and it is legitimate | Pass |
| No unsupported roles or external services | Pass |
| No database actor | Pass |
| CSV persistence shown through repositories only | Pass |
| Boundary-controller-service-repository layering | Pass |
| Checkout review before confirmation | Pass |
| No mutation before confirmation | Pass |
| Final recheck before mutation | Pass |
| Funds/package/deposit/promo/booking persistence after confirmation | Pass |
| Class diagram operation mapping | Pass |
| Code operation mapping | Pass |
| PlantUML block balance | Pass |
| PlantUML `-checksyntax` | Pass |
| Unsupported actor/feature scan | Pass |
| PNG render/export | Not required for this source-level deliverable |

## 9. Final Verdict

Absolute HD-safe at PlantUML source level.

Remaining risk is only presentation-size preference, not source correctness: the diagram is necessarily dense because the selected use case is a full checkout flow with package, promo, equipment, eligibility, and persistence paths. The PlantUML source now passes syntax and block-balance checks and avoids unsupported actors/features.
