# Codex Review

## 2026-05-22 AI Acknowledgement Restoration Review

## Verdict
READY AFTER MINOR FIXES

## Blocker Issues
None for this acknowledgement restoration slice.

## High Issues
None introduced by this documentation slice. The previously missing
`docs/AI_ACKNOWLEDGEMENT.md` artefact has been restored.

## Medium Issues
- The acknowledgement correctly warns that diagram deliverables are still absent from the current working tree. That separate readiness issue remains.
- The repository still uses `docs/HANDOFF.md` and `docs/REVIEW.md` rather than the prompt's preferred `docs/AGENT_HANDOFF.md` and `docs/CODEX_REVIEW.md` names.

## Low Issues
- The acknowledgement is intentionally project-level rather than a line-by-line attribution log; detailed work slices remain in `docs/HANDOFF.md`.

## Missing Tests
None required for this documentation-only slice.

## Unsupported or Outdated Features Detected
No supported admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, extra role, external payment, database, or unsupported dashboard behaviour was introduced.

## Diagram-Code Mismatch
No diagram source was changed. The acknowledgement explicitly avoids claiming that missing diagram files are present.

## README/Run Issues
README now includes a direct pointer to `docs/AI_ACKNOWLEDGEMENT.md`.

## Recommended Next Fix Order
1. Run verification for this documentation slice.
2. Stage and commit `docs/AI_ACKNOWLEDGEMENT.md`, README, handoff, and review changes.
3. Continue final readiness work on diagram artefacts and any required file-name aliases.

Verification:
- `rg -n "^(<<<<<<<|=======|>>>>>>>)" .` -> no remaining conflict markers.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 112 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

## 2026-05-22 Demonstration Flow Guide Review

## Verdict
READY AFTER MINOR FIXES

## Blocker Issues
None for the demonstration-flow documentation slice.

## High Issues
None introduced by this documentation slice.

## Medium Issues
- The new guide is intentionally a manual terminal walkthrough. It does not replace automated regression tests or the black-box test plan.
- Demonstrating some time-sensitive admin check-in branches depends on the current clock and seeded relative booking times; the guide notes this instead of inventing fixed data.

## Low Issues
- The guide is long because it covers public, student, admin, positive paths, destructive paths, and distinct validation messages in one place.

## Missing Tests
None required for this documentation-only slice. Existing automated tests already cover the referenced validators, boundary flows, booking rules, admin no-show/check-out, package/promo, and cancellation/ban paths.

## Unsupported or Outdated Features Detected
No supported admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, extra role, external payment, database, or unsupported dashboard behaviour was introduced.

## Diagram-Code Mismatch
No diagram source was changed. Existing missing-diagram readiness issue remains.

## README/Run Issues
README now points marker rehearsal to `docs/DEMO_FLOW_GUIDE.md`.

## Recommended Next Fix Order
1. Verify the new Markdown and rerun the official `unittest` suite.
2. Leave the pre-existing `data/accounts.csv` runtime change unstaged unless it is intentionally part of the submission.
3. Continue the separate missing artefact work for diagrams and AI acknowledgement.

Verification:
- `rg -n "^(<<<<<<<|=======|>>>>>>>)" .` -> no remaining conflict markers.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 112 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

## 2026-05-22 Merge Conflict Resolution Review

## Verdict
CLOSE BUT NEEDS FIXES

## Blocker Issues
None remaining for the merge-conflict slice after source verification.

## High Issues
- Submission-readiness artefacts remain missing outside this slice: no `diagrams/` directory, no `docs/AI_ACKNOWLEDGEMENT.md`, and no `docs/AGENT_HANDOFF.md` / `docs/CODEX_REVIEW.md` aliases matching the current master prompt.
- `README.md` and `docs/TRACEABILITY_MATRIX.md` still claim diagram and AI acknowledgement artefacts exist. That documentation mismatch should be fixed in the next documentation-readiness slice.

## Medium Issues
- Requirement authority still needs an explicit decision record for no-show strikes: current implementation, tests, README, and `docs/REQUIREMENTS_BASELINE.md` follow the later 13 May clarification that no-show strikes count toward bans, while the current chat prompt includes an older conflicting line saying no-show does not add strikes unless later confirmed.

## Low Issues
- Historical handoff/review entries include older file names and private diagnostic notes. They were preserved to avoid rewriting history during conflict resolution.

## Missing Tests
None for this conflict-resolution slice. Existing regression coverage was rerun.

## Unsupported or Outdated Features Detected
No supported admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, extra role, external payment, database, or unsupported dashboard behaviour was introduced by the merge resolution.

## Diagram-Code Mismatch
No diagram source is present in the working tree, so code-diagram alignment cannot currently be verified from repository artefacts.

## README/Run Issues
Run and test commands still work after conflict resolution, but README structure references the missing `diagrams/` directory.

## Recommended Next Fix Order
1. Stage and commit the resolved merge.
2. Restore or replace required diagram deliverables and make traceability truthful.
3. Restore `docs/AI_ACKNOWLEDGEMENT.md` or update the accepted documentation set if the course/team intentionally renamed it.
4. Record the no-show strike authority decision in `docs/REQUIREMENTS_BASELINE.md` if continuing with the 13 May clarification.

Verification:
- `rg -n "^(<<<<<<<|=======|>>>>>>>)" .` -> no remaining conflict markers.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 112 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

## 2026-05-22 Private Security Scan Review

## Verdict
READY

## Blocker Issues
None found.

## High Issues
None found.

## Medium Issues
None found.

## Low Issues
- Source-only private security diagnostic reports two LOW/MEDIUM-confidence hardcoded-password findings for `Student123!` and `Admin1234!`. These are accepted because they are required, documented demo credentials for marker use, and account CSV storage still uses salted PBKDF2 hashes.
- Full diagnostic over tests adds three LOW fixture-string findings; these are test-only noise.
- Repository documentation still has a separate readiness mismatch around deleted/renamed diagram and AI acknowledgement deliverables; this slice did not restore or rewrite those files.

## Missing Tests
None identified. Authentication hashing, legacy migration, hidden prompts, and admin-gated reset remain covered by the existing regression suite.

## Unsupported or Outdated Features Detected
No supported admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, extra role, external payment, database, or unsupported dashboard implementation was introduced.

## Diagram-Code Mismatch
No new mismatch found. This slice changed security-review documentation only.

## README/Run Issues
No README run-command change required. Demo credentials remain intentionally documented for marker use.

## Recommended Next Fix Order
1. Keep this security scan slice uncommitted until the final combined commit.
2. Do not hide or obfuscate required demo credentials solely to silence a private scanner.
3. Handle the diagram/AI acknowledgement documentation mismatch as a separate documentation-readiness slice.

Verification:
- Private full security diagnostic: `main.py`, `src`, and `tests` -> 5 LOW findings.
- Private source security diagnostic: `main.py` and `src` -> 2 LOW findings, both required demo credential constants.
- No high or medium severity production findings.
- Temporary security-scan venv, pip cache, and JSON outputs were removed.

## 2026-05-22 Private Pylint Review

## Verdict
READY AFTER MINOR FIXES

## Blocker Issues
None found after production lint triage.

## High Issues
None found.

## Medium Issues
None found for production behaviour.

## Low Issues
- Source-only lint still reports 173 convention/refactor findings: mostly line length, argument-count/facade signatures, duplicate repository/test-like patterns, explicit terminal menu branching, small package marker classes, and the intentional `main.py` import after `sys.path` setup.
- Full lint over `tests` remains noisy because the boundary-flow tests intentionally use private helper access, monkeypatching, and fake renderers.
- Repository documentation still has a separate readiness mismatch around deleted/renamed diagram and AI acknowledgement deliverables; this slice did not restore or rewrite those files.

## Missing Tests
None identified. The touched parsing helpers, terminal capacity prompt, and package initialisers are covered by compile and the existing regression suite.

## Unsupported or Outdated Features Detected
No supported admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, extra role, external payment, database, or unsupported dashboard implementation was introduced.

## Diagram-Code Mismatch
No new mismatch found. The source changes are local lint cleanups with no class, method, relationship, or sequence-flow change.

## README/Run Issues
No README run-command change required. The submitted runner remains `python -m unittest discover -s tests`.

## Recommended Next Fix Order
1. Keep this lint slice uncommitted until the final combined commit.
2. Do not chase remaining broad line-length and too-many-* findings without a dedicated refactor plan and focused tests.
3. Handle the diagram/AI acknowledgement documentation mismatch as a separate documentation-readiness slice.

Verification:
- Private full lint diagnostic before cleanup: `main.py`, `src`, and `tests` -> 697 messages.
- Private source lint diagnostic after cleanup: `main.py` and `src` -> 173 convention/refactor messages only.
- Selected true-issue lint codes after cleanup: `E`, `F`, `W0612`, `W0707`, `C0327`, and `C0305` -> 0.
- Temporary lint venv and pip cache were removed.

## 2026-05-22 Private Static Type Review

## Verdict
READY

## Blocker Issues
None found after source-only static type diagnostic and official regression.

## High Issues
None found.

## Medium Issues
None found for production code after the fix.

## Low Issues
- Full private type checking of `tests` still reports expected dynamic-test-fixture noise from monkeypatching controller/menu methods, assigning `ScriptedRenderer` fakes, and using repository `find_*` methods after test assertions. This is not a production-code type defect.
- Repository documentation still has a separate readiness mismatch around deleted/renamed diagram and AI acknowledgement deliverables; this slice did not restore or rewrite those files.

## Missing Tests
None identified. The changed wallet-menu guard is covered by the existing boundary-flow and full regression suite.

## Unsupported or Outdated Features Detected
No supported admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, extra role, external payment, database, or unsupported dashboard implementation was introduced.

## Diagram-Code Mismatch
No new mismatch found. The source change is a local guard rewrite with no class, method, relationship, or sequence-flow change.

## README/Run Issues
No README run-command change required. The submitted runner remains `python -m unittest discover -s tests`.

## Recommended Next Fix Order
1. Keep this static type slice uncommitted until the final combined commit.
2. Avoid rewriting dynamic boundary tests solely for a private type checker unless the team later adopts a persistent type-check policy.
3. Handle the diagram/AI acknowledgement documentation mismatch as a separate documentation-readiness slice.

Verification:
- Private full diagnostic before the fix: `main.py`, `src`, and `tests` -> 410 errors; only one production-code error was found.
- Private source diagnostic after the fix: `main.py` and `src` -> 0 errors, 0 warnings, 0 informations.
- `python -m unittest discover -s tests` -> 112 tests passed.
- Temporary type-check venv and pip cache were removed.

## 2026-05-22 Private Pytest Runner Review

## Verdict
READY

## Blocker Issues
None found after official and private runner regression.

## High Issues
None found.

## Medium Issues
None found for this test-runner diagnostic slice.

## Low Issues
- Direct private `pytest tests` collection fails unless `tests` and `src` are added to `PYTHONPATH`, because the suite is intentionally written for `python -m unittest discover -s tests`. This does not affect the required assessment runner.
- Repository documentation still has a separate readiness mismatch around deleted/renamed diagram and AI acknowledgement deliverables; this slice did not restore or rewrite those files.

## Missing Tests
None identified for the requested booking/funds/cancellation regression scope. Existing tests cover booking window/duration/advance/conflict/overlap/final-recheck paths, internal funds and package/promo paths, cancellation preview/refund/strike/ban paths, and admin no-show/deposit paths.

## Unsupported or Outdated Features Detected
No supported admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, extra role, external payment, database, or unsupported dashboard implementation was introduced.

## Diagram-Code Mismatch
No new mismatch found. This slice changed verification documentation only.

## README/Run Issues
No README run-command change required. The submitted runner remains `python -m unittest discover -s tests`.

## Recommended Next Fix Order
1. Keep this pytest diagnostic slice uncommitted until the final combined commit.
2. Continue using private external tools only outside the repository and remove generated caches after each pass.
3. Handle the diagram/AI acknowledgement documentation mismatch as a separate documentation-readiness slice.

Verification:
- `python -m unittest discover -s tests` -> 112 tests passed.
- Private diagnostic with temporary environment and `PYTHONPATH=tests;src`: `python -m pytest -q tests --tb=short` -> 112 tests passed, 6 subtests passed.
- Temporary pytest venv, pip cache, and `.pytest_cache` were removed.

## 2026-05-22 Private Maintainability Metrics Review

## Verdict
READY

## Blocker Issues
None found after official regression.

## High Issues
None found.

## Medium Issues
None found for this metrics/refactor slice.

## Low Issues
- Several terminal boundary methods remain C-level because they encode explicit menu dispatch, retry/back, validation, and confirmation flows. They should be refactored only with focused boundary tests because broad extraction could weaken demo readability.
- `AdminService.check_out` and `BookingService.prepare_checkout` remain C-level candidates for later service-layer cleanup.
- Repository documentation still has a separate readiness mismatch around deleted/renamed diagram and AI acknowledgement deliverables; this slice did not restore or rewrite those files.

## Missing Tests
None identified. Focused room-search and service-edge tests passed, and the full suite passed after the refactor.

## Unsupported or Outdated Features Detected
No supported admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, extra role, external payment, database, or unsupported dashboard implementation was introduced.

## Diagram-Code Mismatch
Current `HEAD` does not track diagram files. Traceability was updated for the new `RoomService` helper mapping.

## README/Run Issues
No README run-command change required.

## Recommended Next Fix Order
1. Keep this maintainability metrics slice uncommitted until the final combined commit.
2. Consider a later targeted refactor for `BookingService.prepare_checkout` or `AdminService.check_out` before broad terminal menu extraction.
3. Handle the diagram/AI acknowledgement documentation mismatch as a separate documentation-readiness slice.

Verification:
- Full project average cyclomatic complexity -> A (`2.387650085763293`).
- `RoomService.search_rooms` -> A (`4`), down from C (`16`).
- `RoomService.validate_available` -> A (`3`), down from C (`13`).
- `RoomService` maintainability index -> A (`53.83`).
- `python -m unittest discover -s tests -p "test_room_booking.py"` -> 15 tests passed.
- `python -m unittest discover -s tests -p "test_service_edges.py"` -> 15 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 112 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

## 2026-05-22 Private Dead-Code Review

## Verdict
READY

## Blocker Issues
None found after official regression.

## High Issues
None found.

## Medium Issues
None found for this dead-code slice.

## Low Issues
- Dead-code diagnostics remain advisory. This pass removed only directly confirmed unused private wrappers and kept still-used ban-status row helpers.
- Repository documentation still has a separate readiness mismatch around deleted/renamed diagram and AI acknowledgement deliverables; this slice did not restore or rewrite those files.

## Missing Tests
None identified. Existing boundary-flow tests still cover the active-ban notice, profile/wallet ban-status rows, and conduct-history ban table output.

## Unsupported or Outdated Features Detected
No supported admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, extra role, external payment, database, or unsupported dashboard implementation was introduced.

## Diagram-Code Mismatch
No new mismatch found in tracked files. Current `HEAD` does not track diagram files; traceability was updated to remove references to the deleted private wrappers.

## README/Run Issues
No README run-command change required.

## Recommended Next Fix Order
1. Keep this dead-code slice uncommitted until the final combined commit.
2. Handle the diagram/AI acknowledgement documentation mismatch as a separate documentation-readiness slice.
3. Continue with the next private diagnostic slice only after rechecking current uncommitted diff scope.

Verification:
- Private dead-code diagnostic over `main.py`, `src`, and `tests` -> no findings after fixes.
- Direct reference check for removed method names -> no remaining references.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 112 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

## 2026-05-22 Private Static Quality Review

## Verdict
READY

## Blocker Issues
None found after official regression.

## High Issues
None found.

## Medium Issues
None found for this code-quality slice.

## Low Issues
- Strict complexity diagnostics still flag boundary-menu methods that intentionally keep terminal retry/back/confirmation flow explicit.
- The full-format diagnostic was not applied because it would reflow many existing multiline blocks and create broad non-behavioural churn.
- Repository documentation still has a separate readiness mismatch around deleted/renamed diagram and AI acknowledgement deliverables; this slice did not restore or rewrite those files.

## Missing Tests
None identified. Existing boundary-flow and service tests cover the touched menu dispatch and parser paths.

## Unsupported or Outdated Features Detected
No supported admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, extra role, external payment, database, or unsupported dashboard implementation was introduced.

## Diagram-Code Mismatch
No new mismatch found. The slice added private module constants and import-order cleanup only; no class relationship or sequence flow changed.

## README/Run Issues
No README run-command change required. The current README still contains separate stale references to tracked diagram and AI acknowledgement files removed by recent documentation commits.

## Recommended Next Fix Order
1. Handle the diagram/AI acknowledgement documentation mismatch as a separate documentation-readiness slice.
2. Consider a future boundary-helper refactor only if the team wants to lower strict complexity diagnostics without weakening terminal flow clarity.

Verification:
- Private default lint diagnostic over `main.py`, `src`, and `tests` -> passed after fixes.
- Private import-order diagnostic over `main.py`, `src`, and `tests` -> passed after fixes.
- Private magic-number comparison diagnostic over `main.py`, `src`, and `tests` -> passed after fixes.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 112 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

## 2026-05-18 Detailed Sequence Diagram Absolute PlantUML Review

## Verdict
ABSOLUTE HD-SAFE AT PLANTUML SOURCE LEVEL

## Blocker Issues
None found after the source-level PlantUML hardening pass.

## High Issues
None remaining in `diagrams/detailed_sequence_diagram.plantuml`.

## Medium Issues
None remaining for source correctness. PNG/image export was intentionally not used because the requested deliverable is the PlantUML source file.

## Low Issues
- The sequence is necessarily dense because it covers a full booking slice: search, room selection, retryable request collection, side-effect-free checkout, final confirmation recheck, package usage, internal funds, equipment deposit, promo redemption, and transaction history.

## Unsupported or Outdated Features Detected
No unsupported roles, database actor, external payment/bank/gateway actor, password reset/change, admin price editing, manual availability source of truth, equipment quantity management, email server, or notification service was introduced.

## Diagram-Code Mismatch
Resolved source-level risks that could weaken A3 Task 2 marking:
- Booking request retry branches now follow `StudentMenu._collect_booking_request()` order.
- Boundary validation is routed through `BookingController` and `BookingService`, not directly to repositories or validators.
- `student_account_id` is used consistently instead of ambiguous `student_id`.
- Final confirmation shows the `prepare_checkout(...)` recheck before any CSV write or balance/package/deposit/promo mutation.
- Transaction entity creation and transaction repository persistence are explicit in all successful commit branches.

Verification:
- PlantUML block-balance check -> passed.
- PlantUML `-checksyntax` -> passed.
- Unsupported actor/feature scan -> passed.

## 2026-05-18 Detailed Class Diagram HD-Safety Review

## Verdict
READY AFTER LOCAL PLANTUML RENDERING

## Blocker Issues
None found after the diagram/source-alignment check and full regression.

## High Issues
None found in the patched class diagram source.

## Medium Issues
- PlantUML rendering is still not available in this environment, so visual layout/export readability must be checked in a PlantUML-enabled environment before final submission.

## Low Issues
- The diagram deliberately keeps the BCE-only course stereotype rule, so service, repository, validator, and utility support classes remain marked as technical `<<Controller>>` classes while package names preserve the implementation layers.

## Missing Tests
None identified. This slice changed diagram/docs only.

## Unsupported or Outdated Features Detected
No unsupported roles, admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, external payment, database, or unsupported dashboard behaviour was introduced.

## Diagram-Code Mismatch
Resolved the audit findings that could weaken Task A1 marking:
- Added the missing `CheckoutService.calculate_quote(..., package_usages: tuple[PackageUsage, ...] = ())` parameter.
- Added requirement-relevant `StudentMenu` room-search, checkout request, cancellation review, numbered booking, and history display helper operations that are implemented in code.
- Tightened `MenuRenderer.prompt_value()` and `prompt_secret()` to the generic `Callable[[str], T] -> T | None` signatures used in code.
- Added a `PackageUsage` to `PackagePurchase` dependency for package-ID traceability.
- Reworked core student/room/booking associations to show navigability direction for CSV-ID references and added a note explaining that domain links are persisted through CSV IDs.
- Clarified enum notation, technical exception-class omission, and the current 13 May no-show/confirm-show clarification in the legend/notes.

## README/Run Issues
No README change required. The run and test commands remain unchanged.

## Recommended Next Fix Order
1. Render `diagrams/detailed_class_diagram.plantuml` locally with PlantUML and inspect readability at final submission size.
2. Commit the diagram/docs slice if the rendered layout is acceptable.
3. Do not push unless explicitly requested.

Verification:
- Custom PlantUML/source-alignment check -> passed for 60 diagram elements.
- `python -m compileall .` -> passed.
- `python -m unittest discover -s tests` -> 112 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warning only.

## 2026-05-16 Student Main-Menu Ban Notice Review

## Verdict
READY

## Blocker Issues
None found after full regression.

## High Issues
None found.

## Medium Issues
- The slice is intentionally uncommitted because the current request did not ask for a commit.

## Low Issues
- PlantUML rendering was not run; no class or method signature changed for this UI notice.

## Missing Tests
None identified. Boundary-flow assertions now cover a normal student main menu with no ban notice and a banned student main menu with the banned-until notice.

## Unsupported or Outdated Features Detected
No unsupported role, admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, external payment, database, or unsupported dashboard behaviour was introduced.

## Diagram-Code Mismatch
No new mismatch found.

## README/Run Issues
README now states that the student main menu shows an active booking-ban notice when booking access is suspended. Run and test commands are unchanged.

## Recommended Next Fix Order
1. Review the uncommitted UI notice diff.
2. Commit if accepted.
3. Push only if explicitly requested.

Verification:
- `python -m unittest discover -s tests -p "test_boundary_flows.py"` -> 13 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- `python -m unittest discover -s tests` -> 112 tests passed.

## 2026-05-16 Student Table Formatting Review

## Verdict
READY

## Blocker Issues
None found in this slice.

## High Issues
None found.

## Medium Issues
None found.

## Low Issues
- PlantUML rendering was not run in this environment; the class diagram source was updated for the new `StudentMenu` table-formatting helpers.

## Missing Tests
None identified. Updated boundary-flow assertions so profile, wallet summary, booking history, money history, package usage, and strike/ban history expose table headers and key table values.

## Unsupported or Outdated Features Detected
No unsupported role, admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, external payment, database, or unsupported dashboard behaviour was introduced.

## Diagram-Code Mismatch
No new mismatch found. `diagrams/detailed_class_diagram.plantuml` now lists `StudentMenu._print_table()`, booking-access row helpers, and ban row helpers.

## README/Run Issues
README now states that profile and Wallet & History views are table-formatted. Run and test commands are unchanged.

## Recommended Next Fix Order
1. Commit this student table-formatting slice.
2. Push only if explicitly requested.

Verification:
- `C:\Users\enosh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m unittest discover -s tests -p "test_boundary_flows.py"` -> 13 tests passed.
- `C:\Users\enosh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m unittest discover -s tests` -> 112 tests passed.
- `C:\Users\enosh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

## 2026-05-16 Student Ban Visibility Review

## Verdict
READY

## Blocker Issues
None found in this slice.

## High Issues
None found.

## Medium Issues
None found.

## Low Issues
- PlantUML rendering was not run in this environment; the class diagram source was updated for the new student ban display helpers.

## Missing Tests
None identified. Added boundary-flow assertions proving profile, wallet, and conduct-history views show active ban status, reason, expiry, and booking reactivation date.

## Unsupported or Outdated Features Detected
No unsupported role, admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, external payment, database, or unsupported dashboard behaviour was introduced.

## Diagram-Code Mismatch
No new mismatch found. `diagrams/detailed_class_diagram.plantuml` now lists the student ban display helpers added to `StudentMenu`.

## README/Run Issues
README now states that Wallet & History shows detailed ban status, reason, and reactivation information. Run and test commands are unchanged.

## Recommended Next Fix Order
1. Commit this student ban visibility slice.
2. Push only if explicitly requested.

Verification:
- `python -m unittest discover -s tests -p "test_boundary_flows.py"` could not run because `python` is not on PATH in this shell.
- `C:\Users\enosh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m unittest discover -s tests -p "test_boundary_flows.py"` -> 13 tests passed.
- `C:\Users\enosh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m unittest discover -s tests` -> 112 tests passed.
- `C:\Users\enosh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

## 2026-05-16 NEWBIE20 Package-Hours Clarification Review

## Verdict
READY

## Blocker Issues
None found after full regression.

## High Issues
None found.

## Medium Issues
- Changes are not committed yet.

## Low Issues
- PlantUML rendering was not run in this environment; the sequence source was updated manually to show the new promo/package conflict branch.

## Missing Tests
None identified. Added focused regression coverage for `NEWBIE20` rejection when package hours are applied and for promo ineligibility after a package-paid first booking.

## Unsupported or Outdated Features Detected
No unsupported role, admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, external payment, database, or unsupported dashboard behaviour was introduced.

## Diagram-Code Mismatch
No new mismatch found. `diagrams/detailed_sequence_diagram.plantuml` now plans package usage before promo eligibility and includes the `NEWBIE20` plus package-hours rejection branch.

## README/Run Issues
README now states that `NEWBIE20` is not combinable with package-hour payment. Run and test commands are unchanged.

## Recommended Next Fix Order
1. Review and commit this rule slice.
2. Push only if explicitly requested.

Verification:
- `python -m unittest discover -s tests -p "test_funds_package_promo.py"` -> 11 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- `python -m unittest discover -s tests` -> 112 tests passed.

## 2026-05-15 Student Booking Shortcut Adjustment Review

## Verdict
READY

## Blocker Issues
None found after full regression.

## High Issues
None found.

## Medium Issues
- The slice is intentionally uncommitted because the current request did not ask for a commit.
- Runtime CSV changes are present in `data/accounts.csv`, `data/packages.csv`, and `data/transactions.csv`; they are not part of this UI change and should not be staged unless deliberately preserving that demo data state.

## Low Issues
- PlantUML rendering was not run. No new class or method signature was added by this adjustment beyond the already-documented wallet helpers.

## Missing Tests
None identified. Boundary coverage now checks the direct main-menu `View bookings` dispatch and confirms wallet no longer lists direct `View bookings`.

## Unsupported or Outdated Features Detected
No unsupported role, admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, external payment, database, or unsupported dashboard behaviour was introduced.

## Diagram-Code Mismatch
No new mismatch found. The class diagram already includes the relevant `StudentMenu` methods.

## README/Run Issues
README now describes the student main-menu booking list separately from `Wallet & History`. Run and test commands are unchanged.

## Recommended Next Fix Order
1. Review the uncommitted UI diff.
2. If accepted, stage only the source/test/doc files for this UI slice, leaving unrelated runtime CSV changes unstaged unless explicitly required.

Verification:
- `python -m unittest discover -s tests -p "test_boundary_flows.py"` -> 13 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- `python -m unittest discover -s tests` -> 111 tests passed.

## 2026-05-15 Student Wallet and History Menu Review

## Verdict
READY

## Blocker Issues
None found after full regression.

## High Issues
None found.

## Medium Issues
- The slice is intentionally uncommitted because the current request did not ask for a commit.

## Low Issues
- PlantUML rendering was not run in this environment; diagram source was updated to include the new `StudentMenu` wallet/history helper methods.

## Missing Tests
None identified for the changed behaviour. Boundary coverage now exercises the new main-menu numbering and wallet submenu dispatch.

## Unsupported or Outdated Features Detected
No unsupported role, admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, external payment, database, or unsupported dashboard behaviour was introduced. The new submenu only reorganises existing student-facing actions.

## Diagram-Code Mismatch
No new mismatch found. `diagrams/detailed_class_diagram.plantuml` now lists `StudentMenu._wallet()`, `_print_money_history()`, `_print_package_usage()`, and `_print_conduct_history()`.

## README/Run Issues
README terminal-use bullets now describe the `Wallet & History` menu. Run and test commands are unchanged.

## Recommended Next Fix Order
1. Review the uncommitted wallet-menu diff.
2. If accepted, commit the UI grouping slice without pushing unless explicitly requested.

Verification:
- `python -m unittest discover -s tests -p "test_boundary_flows.py"` -> 13 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- `python -m unittest discover -s tests` -> 111 tests passed.

## 2026-05-15 Booking Prompt Immediate Validation Review

## Verdict
READY

## Blocker Issues
None found after full regression.

## High Issues
None found.

## Medium Issues
- The slice is intentionally uncommitted because the user asked not to commit.

## Low Issues
- PlantUML rendering was not run because no diagram source changed.

## Missing Tests
None identified for the changed behaviour. Added boundary coverage for immediate past-start-time validation and immediate package rejection on non-small rooms.

## Unsupported or Outdated Features Detected
No unsupported role, admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, external payment, database, or unsupported dashboard behaviour was introduced.

## Diagram-Code Mismatch
No new mismatch. The implementation change stays within existing `StudentMenu` methods and does not alter public class relationships.

## README/Run Issues
No README change required. Run and test commands remain the same.

## Recommended Next Fix Order
1. Review the uncommitted diff.
2. If accepted, commit the boundary validation fix without pushing unless explicitly requested.

Verification:
- `python -m unittest discover -s tests -p "test_boundary_flows.py"` -> 13 tests passed.
- `python -m unittest discover -s tests -p "test_funds_package_promo.py"` -> 10 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- `python -m unittest discover -s tests` -> 111 tests passed.

## 2026-05-13 Main Merge Conflict Review

## Verdict
READY AFTER MINOR FIXES

## Blocker Issues
None found in the conflict-resolution pass.

## High Issues
None found after full regression.

## Medium Issues
- PlantUML rendering was not run in this environment.

## Low Issues
- The repository now contains historical review entries from both the local business-flow slice and the incoming Sarah ban-status merge; both are retained for audit continuity.

## Missing Tests
None identified for the conflict resolution itself.

## Unsupported or Outdated Features Detected
No unsupported role, database, external payment, password reset/change, admin price editing, manual availability, or equipment inventory behaviour was introduced by the conflict resolution.

## Diagram-Code Mismatch
No new diagram-code mismatch identified in the conflicted files.

## README/Run Issues
Run and test instructions are unchanged by the conflict resolution.

## Recommended Next Fix Order
1. Review the final staged diff.
2. Commit the merge only after user approval.
3. Push only if explicitly requested.

Verification:
- Line-start conflict-marker scan -> no conflict markers found.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- `python -m unittest discover -s tests` -> 111 tests passed.

## 2026-05-13 Business-Flow Rule Review

## Verdict
READY AFTER MINOR FIXES

## Blocker Issues
None found in this slice.

## High Issues
None found after implementation and full regression.

## Medium Issues
- PlantUML rendering was not run locally; diagram source was manually aligned with implementation.

## Low Issues
- Admin confirm-show correction intentionally preserves financial audit rows from the earlier no-show action. This is documented in the requirement baseline, README, black-box plan, and menu text.

## Missing Tests
None identified for the implemented behaviour. Added/updated regression coverage for oldest-first multi-package deduction details, no-show strikes contributing to bans, confirm-show conduct rollback, admin menu dispatch, and confirm-show error paths.

## Unsupported or Outdated Features Detected
No unsupported roles, admin price editing, external payments, equipment inventory quantity management, password reset/change, database use, or manual availability source of truth detected.

## Diagram-Code Mismatch
Detailed class and sequence diagrams were updated for `PackageUsage`, package planning/consumption details, `StrikeType.NO_SHOW`, `ConductService.record_no_show/revert_no_show`, `AdminService.confirm_show`, and admin confirm-show menu/controller flow. Rendering was not run.

## README/Run Issues
README now states package-ID deduction visibility, no-show strike/ban handling, and confirm-show correction. Run/test instructions remain unchanged.

## Recommended Next Fix Order
1. Review the uncommitted business-flow changes.
2. Commit only this source/test/documentation slice if accepted.
3. Render PlantUML diagrams if local tooling becomes available.

Verification:
- `python -m unittest discover -s tests -p "test_cancellation_admin.py"` -> 29 tests passed.
- `python -m unittest discover -s tests -p "test_service_edges.py"` -> 15 tests passed.
- `python -m unittest discover -s tests -p "test_boundary_flows.py"` -> 13 tests passed.
- `python -m unittest discover -s tests` -> 110 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

## 2026-05-13 Sarah Ban Status Merge Review

## Verdict
READY AFTER MINOR FIXES

## Blocker Issues
None found after conflict resolution.

## High Issues
None found after full regression.

## Medium Issues
- PlantUML rendering was not run in this environment.

## Low Issues
- The branch carries historical documentation entries with old test counts from earlier slices. The current merge verification is recorded at the top of `docs/AGENT_HANDOFF.md` and here.

## Missing Tests
None identified for the merge resolution. Existing tests cover the admin create-room required-field behaviour and the enhanced menu rendering paths.

## Unsupported or Outdated Features Detected
No unsupported roles, admin price editing, external payment, equipment inventory quantity management, password reset/change, database use, or manual availability source-of-truth implementation detected.

## Diagram-Code Mismatch
No new class names or sequence flows were introduced by the conflict resolution itself. Diagrams were updated through the merged `origin/main` changes.

## README/Run Issues
Run and test instructions remain unchanged.

## Recommended Next Fix Order
1. Commit the merge resolution on `Sarah_ban_status`.
2. Push `Sarah_ban_status` so GitLab MR !2 can re-evaluate conflicts.
3. Recheck the MR conflict page after the push.

Verification:
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 109 tests passed.

## 2026-05-13 Dead-Code Readiness Review

Scope:
- Ran a private dead-code diagnostic over `main.py`, `src`, and `tests` from a temporary environment outside the repository.
- Focused on likely-unused helpers/constants while treating boundary menu methods, dataclass fields, enum members, and test helper callbacks as possible dynamic false positives.

Findings:
- The diagnostic reported only four central constants in `src/mssrb/util/constants.py`.
- Direct reference checks confirmed `CURRENCY`, `EQUIPMENT_BUNDLE_NAME`, `EQUIPMENT_BUNDLE_DESCRIPTION`, and `ACTIVE_BOOKING_STATUSES` were not yet used by implementation code.
- These values are confirmed business concepts rather than obsolete features, so deleting them would have weakened the central constants layer.

Fix applied:
- Changed `format_money()` to use the central `CURRENCY` constant.
- Changed `EquipmentBundle` so the fixed bundle name, description, and deposit default from central constants.
- Changed active booking checks in `BookingService` and `RoomService` to use one enum-based `ACTIVE_BOOKING_STATUSES` constant.
- Added focused regression assertions for the default fixed additional-equipment bundle.
- Added no project dependency, lock file, config file, or submitted external-library requirement.
- Removed the temporary diagnostic environment before staging.

Verification:
- Private dead-code diagnostic over `main.py src tests` -> no remaining findings.
- `python -m unittest discover -s tests -p "test_utils_validators.py"` -> 7 tests passed.
- `python -m unittest discover -s tests -p "test_room_booking.py"` -> 15 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 108 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warning only.

Residual risk:
- Dead-code diagnostics remain advisory and can miss dynamic terminal paths or over-report callback-style code.
- PlantUML rendering was not part of this slice.

## 2026-05-13 Private Type-Check Review

Scope:
- Ran a private type-check diagnostic over `main.py`, `src`, and `tests` through a temporary local virtual environment only.
- Focused on source signature drift in boundary/controller/service/entity handoffs, not on making private tooling part of the submitted project.

Findings:
- Source-level findings were concentrated in boundary classes where terminal collection methods return `dict[str, object]`, but downstream code expects known `TimeSlot`, `RoomType`, `date`, `time`, `Decimal`, `Booking`, `bool`, and `str` values.
- Admin check-out local variables were initially typed as concrete values, then assigned optional prompt results before narrowing.
- The test helper import `from test_utils import MSSRBTestCase` is valid for the official `unittest discover -s tests` workflow, but an unadjusted type-check run treats it as an untyped external-style import.

Fix applied:
- Added local `cast(...)` calls at boundary handoff points after existing prompt validation had established value shapes.
- Narrowed admin equipment/damage prompt values before assignment.
- Added list element annotations to the scripted renderer test double.
- Added no type-checker configuration file, project dependency, or external package requirement.
- Removed the temporary type-check virtual environment and cache before staging.

Verification:
- Private type check: `main.py src` -> `Success: no issues found in 64 source files`.
- Private type check: adjusted `main.py src tests` diagnostic excluding the duplicate `tests/test_utils.py` helper path -> `Success: no issues found in 73 source files`.
- Unadjusted private type check over `main.py src tests` now reports only `test_utils` helper import resolution findings.
- `py -3.13 -m compileall -q main.py src tests` -> passed.
- `py -3.13 -m unittest discover -s tests` -> 108 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warning only.

Residual risk:
- Type checking is private static evidence and cannot replace `unittest`, black-box scenarios, or requirement review.
- The official test import style remains optimised for `unittest discover`; private type-check commands need an adjusted path/exclude to avoid duplicate helper-module resolution.

## 2026-05-13 Private Static Lint Review

Scope:
- Ran a private static lint check over `main.py`, `src`, and `tests` through a temporary local virtual environment only.
- Treated the result as static-quality evidence for formatting discipline, unused imports, unused local variables, and obvious lint defects.

Findings:
- The private lint check found unused imports in service/test files and one unused demo-seed local variable.
- It also reported import-order warnings for the intentional `sys.path` bootstrap pattern used by `main.py` and `tests/test_utils.py` so the project can run from a clean clone without package installation.

Fix applied:
- Removed unused imports and the unused `tomorrow` seed variable.
- Removed an unused local test variable.
- Left the intentional post-bootstrap imports unchanged.
- Added no lint configuration file, project dependency, or external package requirement.
- Removed the temporary virtual environment and lint cache artifacts before commit.

Verification:
- Private static lint command over `main.py`, `src`, and `tests` -> import-order warnings remain for intentional bootstrap imports; unused-symbol findings were fixed.
- `py -3.13 -m compileall -q main.py src tests` -> passed.
- `py -3.13 -m unittest discover -s tests` -> 108 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warning only.

Residual risk:
- The static-lint diagnostic tooling is private and is not part of submitted project requirements.
- Static lint cannot prove behavioural correctness; it complements the existing `unittest`, coverage, and manual black-box evidence.

## 2026-05-12 Coverage Hardening Review

Scope:
- Expanded the official `unittest` regression suite using private `pytest-cov` diagnostics to locate unexecuted statements.
- Focused on meaningful boundary, service, repository, validator, utility, and security edge assertions rather than coverage-only smoke calls.

Findings:
- The earlier suite covered the main business rules well, but boundary retry/back/error paths and several defensive service branches were not executed.
- One uncovered duplicate-booking branch in `RoomService.validate_available()` was effectively hidden behind the broader same-room overlap branch.

Fix applied:
- Added `tests/test_boundary_flows.py`, `tests/test_service_edges.py`, and `tests/test_utils_validators.py`.
- Added assertions for terminal output, raised exceptions, returned values, and persisted CSV state changes/no-changes.
- Moved the exact duplicate-booking guard before the broader room-overlap guard so the specific rule is reachable and reports the intended error.

Verification:
- `python -m unittest discover -s tests` -> 108 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- Private diagnostic: `.\.coverage-venv\Scripts\python -m pytest tests --cov=src/mssrb --cov-report=term-missing` -> 108 tests passed, `TOTAL 2953 0 100%`.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warning only.
- Private coverage artifacts were removed from the working tree after use.

Residual risk:
- The 100% figure is statement coverage for `src/mssrb`; it is useful white-box evidence, not proof that defects are impossible.
- PlantUML rendering was not part of this testing slice.

## 2026-05-12 Duplicate Code Review

Scope:
- Rechecked implementation code for copy-pasted methods, repeated business-rule conditions, repeated validation, and repeated data lookup logic.

Findings:
- Exact duplicate-method AST scan found no fully duplicated methods.
- The highest-risk duplication was in `CancellationService`: `cancel_booking()` and `preview_cancellation()` repeated the same cancellation validation and outcome calculation.
- Repeated UI prompts, readable output wording, and deterministic demo/test data were not treated as duplicate business logic.

Fix applied:
- Added transient `CancellationOutcome` calculation DTO.
- Centralized cancellation validation, late-cancellation detection, room refund calculation, package-hour restoration calculation, and held-deposit lookup in `_cancellation_outcome()`.
- Added `_held_deposit_for()` so preview and commit paths share the same held-deposit lookup rule.
- Updated the detailed class diagram and traceability evidence for the duplicate-code cleanup.

Verification:
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests -p "test_cancellation_admin.py"` -> 27 tests passed.
- `python -m unittest discover -s tests` -> 73 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- Exact duplicate-method AST scan -> 0 exact duplicate methods.

## 2026-05-12 Magic Number and God-Class Review

Scope:
- Rechecked the implementation against tutor comments on magic numbers and God classes.

Findings:
- Core booking limits, prices, package values, promo value, equipment deposit, room capacities, advance windows, cancellation thresholds, refund rates, strike limit, and ban length are already centralized in `src/mssrb/util/constants.py`.
- Remaining logic-level bare numbers were mostly time/unit conversions, week length, input-length checks, and the active-booking-limit message.
- UI strings, error messages, docstrings, tests, and demo seed data intentionally retain explanatory numbers where they improve marker/user clarity.
- No typical God class was found. The largest classes are terminal boundary/demo-data classes, but they do not combine UI, business rules, validation, and CSV persistence in one class.

Fix applied:
- Added named constants for week length, day/hour/minute/second conversion, student ID digit count, password minimum length, and booking duration increment.
- Replaced logic-level bare numbers in booking duration validation, booking-window conversion, cancellation-hour conversion, time-slot minute conversion, and weekly opening-hour generation.
- Kept explanatory UI/docstring wording unchanged after review.

Verification:
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 73 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- Static class scan showed large boundary/demo classes but no class mixing UI, business logic, validation, and persistence responsibilities.

## 2026-05-12 Python Formatting and Indentation Review

Scope:
- Rechecked all Python implementation and test files against the tutor clarification on indentation, syntax, formatting, and consistent code layout.

Findings:
- No syntax or indentation errors were found by `compileall` or AST parsing.
- No tab indentation, trailing whitespace, or non-4-space indentation levels were found.
- The remaining formatting issue was readability: 30 Python lines exceeded the 120-character audit threshold, mostly long demo seed transaction calls and a few long terminal/service/test calls.

Fix applied:
- Reflowed long calls and expressions using standard Python multiline formatting.
- Kept business rules, method order, CSV schemas, seed values, tests, and terminal workflows unchanged.
- Added no external formatter, package, or project dependency.

Verification:
- `python -m compileall -q main.py src tests` -> passed.
- Custom formatting audit over 71 Python files -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- `python -m unittest discover -s tests` -> 73 tests passed.

## 2026-05-12 Admin Controller Dependency Self-Check

Scope:
- Rechecked the implementation against the tutor clarification that a good design should avoid all-to-all class dependencies, classes knowing internal details of other classes, and broad changes being required for one class change.
- Applied one narrow refactor to remove the last avoidable admin controller dependency fan-out.

Design findings:
- `AdminController` still depended on both `AdminService` and `RoomService` even though admin room creation, update, opening-hours replacement, deletion, and unsupported room actions already flowed through `AdminService`.
- This was not a behaviour bug, but it added an unnecessary class diagram line and made the controller know more service structure than required.

Fix applied:
- Added `AdminService.list_rooms()` as the admin-facing room catalogue facade.
- Changed `AdminController` so it only depends on `AdminService`.
- Updated the composition root and detailed class diagram to remove `AdminController --> RoomService`.

Coupling result:
- `AdminController` constructor dependency count is now 1: `admin_service`.
- Controller-to-repository imports under `src/mssrb/controller/` and `src/mssrb/boundary/` remain zero.
- Boundary code does not reach through controller attributes into nested services.

Verification:
- `python -m unittest discover -s tests` -> 73 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- Static dependency audit showed `AdminController layer=controller methods=11 ifs=0 init_deps=1 deps=[admin_service]`.
- PlantUML rendering was not run because local PlantUML tooling remains unavailable.

## 2026-05-11 Low-Coupling Design Review

Scope:
- Reviewed the current implementation against the tutor clarification that final polishing should avoid highly coupled class designs, all-to-all dependencies, and brittle if/else-driven extension points.
- Applied a narrow design slice that improves layer boundaries without changing MSSRB behaviour, requirements, CSV schemas, seed data, or terminal workflows.

Design findings:
- The code already follows a clear boundary/controller/service/repository/entity/validator/util package structure, but a few controller/boundary classes still knew too much about lower layers.
- `RoomController` depended directly on `RoomRepository` for room details; this created a controller-to-CSV persistence link.
- `StudentController` depended directly on `StrikeRepository` for conduct history; this bypassed service-layer conduct rules.
- `StudentMenu` reached through `BookingController` into service internals for booking clocks and cancellation filtering.
- `AdminMenu` reached through `AdminController` into `AdminService.clock` for booking ordering.
- Strike/ban creation and strike-window reset logic lived inside cancellation logic rather than a focused conduct service.

Fix applied:
- Added `RoomService.room_details()` and made `RoomController` depend only on `RoomService`.
- Added booking validation and cancellable-booking facade methods to `BookingController`, so `StudentMenu` no longer reaches into `BookingService` or `CancellationService` internals.
- Added `AdminController.sorted_bookings()` and `AdminService.sorted_bookings()` so booking-list ordering no longer requires boundary access to service internals.
- Added `ConductService` to own late-cancellation strikes, booking bans, active-ban validation, lazy ban expiry, and strike-window counting.
- Updated `BookingService` and `CancellationService` to depend on `ConductService` for conduct rules instead of manipulating strike/ban repository records directly.
- Updated the detailed class diagram, detailed sequence diagram, diagram-code audit, and traceability matrix to show the reduced coupling.

Coupling result:
- Controller-to-repository imports under `src/mssrb/controller/` are now zero.
- Boundary code no longer uses `booking_controller.booking_service` or `booking_controller.cancellation_service` internal chains.
- Conduct persistence is isolated behind `ConductService`; strike and ban rules now have one service owner.

Verification:
- `python -m unittest discover -s tests` -> 73 tests passed during the refactor.
- `python -m compileall -q main.py src tests` -> passed during the refactor.
- Static import audit confirmed no `from mssrb.repository...` imports remain under `src/mssrb/controller` or `src/mssrb/boundary`.
- Sequence fragment balance check -> passed.

## 2026-05-11 Post-Merge Update Review

Scope:
- Reviewed the update range starting at `0c99ffd` (`Merge origin/main preserving local data state`) through `7b1aa1f` (`Merge branch 'Sarah_ban_status' into 'main'`).
- Also checked the adjacent new persistence commit `3f8e97a` because it was part of the current local delta after the previous audited baseline.

Findings:
- No supported admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, extra role, external payment, database, or unsupported dashboard implementation was introduced.
- `3f8e97a` is requirement-compatible: CSV writes now use a same-directory temporary file and standard-library `os.replace()`; persistence remains CSV/text only.
- The Sarah room-browse UI commits changed only `StudentMenu._print_room_results()` and did not move business rules into the boundary layer.
- The Sarah commits introduced committed whitespace defects in `student_menu.py`; the atomic-write test file also had a committed EOF blank-line defect when checked as a commit range. These were style/discipline issues, not behaviour defects.

Fix applied:
- Removed trailing whitespace and cleaned local formatting in `StudentMenu._print_room_results()`.
- Removed the extra EOF blank line from `tests/test_csv_repository.py`.

Verification:
- Before cleanup: `python -m unittest discover -s tests` -> 73 tests passed.
- Before cleanup: `python -m compileall -q main.py src tests` -> passed.
- Before cleanup: `git diff --check 0c99ffd^1..HEAD` -> failed on committed trailing whitespace in `student_menu.py`.
- After cleanup: `python -m unittest discover -s tests` -> 73 tests passed.
- After cleanup: `python -m compileall -q main.py src tests` -> passed.
- After cleanup: `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

## 2026-05-11 CSV Atomic Write Security Review

Scope:
- Re-audited the repository, local source-document availability, code imports, CSV schemas, docs, diagrams, and current tests before editing.
- Applied a narrow persistence-integrity hardening slice to `CsvRepository.write_rows()`.

Security/code review:
- No supported admin price editing, manual availability source of truth, equipment inventory quantity management, password reset/change, extra role, external payment, database, or unsupported dashboard implementation was detected.
- `CsvRepository.write_rows()` now writes a complete temporary CSV in the same directory and swaps it into place with `os.replace()`, reducing the risk of corrupting existing CSV state if a write is interrupted.
- Temporary CSV files are cleaned up if replacement fails.
- The change uses only Python standard-library modules and keeps all persistent data in CSV/text files under the configured data directory.

Documentation/source review:
- All requested reference documents were found locally except `FIT5136_Class_Diagram.plantuml`.
- `docs/reference/` is absent, so the repository continues to rely on documented external reference locations rather than tracked binary coursework files.
- PlantUML source was inspected but not rendered in this session.

Verification:
- Before edits: `python -m unittest discover -s tests` -> 72 tests passed.
- Before edits: `python -m compileall -q main.py src tests` -> passed.
- Before edits: `git diff --check` -> passed.
- After edit focused check: `python -m unittest discover -s tests -p "test_csv_repository.py"` -> 1 test passed.
- After edit full check: `python -m unittest discover -s tests` -> 73 tests passed.
- After edit compile check: `python -m compileall -q main.py src tests` -> passed.
- After edit whitespace check: `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

## 2026-05-09 HD Demo Data Review

Scope:
- Reviewed the new marker-demo data requirements for package usage, cancellation, no-show, ban activation, and profile-phone scenarios.
- Implemented the data through `SeedService` and existing CSV repositories, with no external dependencies or unsupported features.

Behaviour review:
- Demo reset now seeds four student accounts: package/profile, already-banned, admin-status/no-show, and cancellation/ban-trigger scenarios.
- Student 1 starts at AUD 800.00 with two package records: one 0.5h remaining package and one full 12.0h package.
- `BOOKING-DEMO-CHECKOUT` replaces the older checked-in demo booking identifier for admin check-out testing.
- No post-confirmation no-show reversal feature was added; the supported reversal evidence is declining the confirmation prompt before mutation.

Verification:
- `python -m unittest discover -s tests -p "test_funds_package_promo.py"` -> 10 tests passed.
- `python -m unittest discover -s tests -p "test_cancellation_admin.py"` -> 27 tests passed.
- `python -m unittest discover -s tests` -> 72 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

## 2026-05-04 Local Security Hardening Review

Scope:
- Reviewed the recovered Codex Security repository-wide scan and the current
  uncommitted hardening diff after session resumption.
- Security scan artifacts are stored outside the repository at
  `C:\tmp\codex-security-scans\Applied10_Group05\6ff6867_20260504T124638`.
- This resumption did not change Python behaviour; it records the missing
  internal review evidence for the already-applied local security fixes.

Codex Security findings:
- FD-001 public demo reset before authentication: fixed by requiring valid
  admin credentials before CSV reset.
- FD-002 deterministic unsalted SHA-256 password hashes: fixed with salted
  PBKDF2-SHA256, constant-time comparison, and legacy hash migration on
  successful login.
- FD-003 visible password prompts: fixed by routing login and registration
  passwords through standard-library `getpass`.
- FD-004 negative internal debit/credit sign inversion: fixed by rejecting
  negative debit and credit amounts inside `FundsService`.
- FD-005 CSV formula-leading free text: fixed by neutralising persisted
  free-text fields before CSV write.

Requirement fit:
- The app remains a Python 3.13 terminal application.
- New runtime imports are Python standard library only: `hashlib`, `hmac`,
  `secrets`, and `getpass`.
- Persistence remains CSV/text under `data/`.
- No external libraries, APIs, databases, payment gateways, card/bank handling,
  password reset/change, admin self-registration, price editing, equipment
  stock management, or extra roles were added.

Behaviour review:
- Demo reset remains available for marker walkthroughs but now requires admin
  confirmation.
- Existing SHA-256-only CSV hashes are still accepted only long enough to
  migrate after a successful login, so older demo data does not lock users out.
- CSV formula neutralisation intentionally preserves safety over exact visual
  round-tripping for malicious formula-leading names or descriptions.

Verification:
- `python -m unittest discover -s tests` -> 63 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with only normal Windows LF-to-CRLF warnings.
- The external Codex Security report marks all five findings as fixed.

Remaining risks:
- The security hardening slice is still uncommitted by user request.
- Demo credentials are intentionally documented for assessment demonstration.
- PlantUML rendering still depends on local PlantUML tooling.

## 2026-05-04 Phone Error Message Review

Scope:
- Improved the validation message for 9-digit Australian mobile-looking input such as `452580124`.

Behaviour review:
- Accepted phone formats are unchanged.
- The validator still rejects the value, but now explains that Australian mobile numbers must start with `04`.

Verification:
- `python -m unittest discover -s tests` -> 57 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- Registration terminal smoke showed the new leading-zero message.

## 2026-05-04 Booking Date and Opening-Hours Scope Review

Scope:
- Added immediate date-only booking validation so dates outside the 3-week window are rejected before asking for start time or duration.
- Clarified admin opening-hours input as same-day only and improved the validation message for overnight/24-hour attempts.

Behaviour review:
- Overnight and 24-hour opening schedules were not implemented because they are not confirmed by the 27 April tutor update and would require cross-date availability semantics.
- Existing service-layer booking validation remains the final authority; the new student-menu check is only an earlier UI guard.

Verification:
- `python -m unittest discover -s tests` -> 56 tests passed.

## 2026-05-04 Opening-Hours Display Review

Scope:
- Added readable opening-hour display to admin room lists, admin opening-hours update selection, student room browsing, student booking request/review, and public room browsing/details.
- Reused one terminal formatting helper so daily schedules appear as `Daily HH:MM-HH:MM` and non-uniform weekly schedules remain readable by weekday.

Behaviour review:
- No booking, cancellation, price, package, promo, deposit, role, or CSV schema rules were changed.
- Opening hours remain persisted in `opening_hours.csv` and enforced by `RoomService.validate_available`; this slice only makes the saved hours visible in the terminal UI.

Verification:
- `python -m unittest discover -s tests` -> 55 tests passed.
- `python -m compileall -q main.py src tests` -> passed.

## 2026-05-03 Class Diagram Rubric Hardening Review

Scope:
- Hardened `diagrams/detailed_class_diagram.plantuml` against A3 Part A
  marking risks raised in the latest diagram critique.
- Kept the existing Python implementation as source of truth and made no code,
  CSV schema, menu, or test changes.

Behaviour review:
- The class diagram now uses only the course-facing `<<Boundary>>`,
  `<<Controller>>`, and `<<Entity>>` stereotypes where a stereotype is applied.
  Package names still show the real implementation layers for services,
  repositories, validators, and utilities.
- Enum stereotypes were removed so enum blocks are not presented as domain
  entity classes.
- `CheckoutQuote` is marked `<<Entity>>` to satisfy the course's three
  stereotype rule for classes. The diagram keeps a note that it is a transient
  checkout review DTO, not persisted, and causes no booking/funds/package/deposit
  mutation by itself.
- `*args`/`**kwargs` forwarding signatures were replaced with formal business
  parameters and return types where those methods represent admin room/check-out
  operations. The corresponding `AdminController` and `AdminService` wrappers
  were micro-tuned to use those concrete signatures in code.
- `register_with_role()` was removed from the final class diagram because it is
  not a supported user-facing workflow; the diagram now notes student
  self-registration and default-admin setup only.
- `EquipmentBundle` remains in the diagram because it is a real dataclass, but
  notes clarify that it is an unlimited bundle concept with no inventory
  quantity management.
- Repository composition links now show the actual one-CSV or two-CSV helper
  ownership, including `RoomRepository` and `StrikeRepository`.
- A mechanical class/method/attribute mapping check found no missing classes or
  methods. The only attribute drift found was `FixedClock.fixed_now`, corrected
  to the implemented `_fixed_now` field.

Remaining risks:
- `<<Controller>>` is intentionally used for implementation helpers such as
  services, repositories, validators, `AppContext`, and clock classes to satisfy
  the course's three-stereotype instruction. The package names preserve the
  actual layer semantics.
- Enums are intentionally left without stereotypes because they are not class
  blocks. `CheckoutQuote` is stereotyped for the rubric and clarified by note.
- PlantUML rendering still depends on local PlantUML tooling being available.
- This section supersedes earlier review wording that described
  service/repository/validator-specific stereotypes as the final class-diagram
  style.

Code micro-tunes:
- `AdminController` and `AdminService` forwarding methods now use concrete
  formal parameters and return types instead of `*args`/`**kwargs`.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 54 tests passed.
- Final verification: `python -m unittest discover -s tests` -> 54 tests passed.
- `git diff --check` returned no whitespace errors; Git printed normal Windows
  LF-to-CRLF warnings.
- Local `plantuml` command was not available, so image rendering was not
  performed.

## 2026-05-03 Full Diagram Resync Review

Scope:
- Resynchronised all PlantUML files under `diagrams/` with the current codebase after the recent UI, registration, cancellation-preview, and large-room rule commits.
- Updated `docs/DIAGRAM_CODE_ALIGNMENT_AUDIT.md`, `docs/TRACEABILITY_MATRIX.md`, and handoff notes.

Behaviour review:
- No Python code, CSV schema, seed data, menu behaviour, validation rule, or test was changed.
- The class diagram now includes the current terminal helper methods for registration/search, student room browsing and booking request review, cancellation preview display, and admin numbered selection/review/parser helpers.
- The sequence diagram now shows the implemented local booking input parsing/window validation, checkout "Modify booking request" retry branch, and retry/back choices after checkout preparation or final confirmation errors.

Remaining risks:
- PlantUML rendering tooling still needs to be available separately for visual layout inspection.
- The sequence diagram remains focused on the primary student room-search and checkout-confirmation flow; cancellation preview is represented in the class diagram and traceability matrix, not as a separate sequence scenario.

Code micro-tunes:
- None. This slice was diagram/docs only.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 54 tests passed.
- Sequence fragment balance check: no unclosed `alt`/`opt`/`loop` fragments.
- After diagram/docs resync: `python -m unittest discover -s tests` -> 54 tests passed.

## 2026-05-02 Large-Room Rule Confirmation Review

Scope:
- Updated large-room late-cancellation threshold from the previous documented assumption to the confirmed 4-hour threshold.
- Preserved existing large-room 24-hour advance booking, 2-hour minimum duration, and no-show full-payment forfeiture rules.
- Added regression coverage for large-room minimum duration, on-time cancellation more than 4 hours before start, late cancellation within 4 hours with 30% refund, and large-room no-show forfeiture.
- Updated requirement baseline, traceability, black-box test plan, README, AI acknowledgement, and handoff notes.

Behaviour review:
- Large rooms must still be booked at least 24 hours in advance.
- Large-room bookings must still be at least 2 hours long.
- Cancelling a large room less than 4 hours before start now records a late-cancellation strike and refunds 30% of the room payment.
- Large-room no-show still forfeits the full room payment; later 2026-05-13 business-flow work supersedes the old conduct handling so no-show now records a conduct strike.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 51 tests passed.
- After edits: `python -m unittest discover -s tests` -> 54 tests passed.

## 2026-04-29 Registration Field-Level Validation Review

Scope:
- Added central 8-digit numeric student ID validation in `AccountValidator` and `AuthService`.
- Updated public registration prompts so student ID, Monash student email, password, and phone are validated before final registration submission.
- Updated seed/demo student IDs and tracked CSV data from `S...` values to 8-digit numeric IDs.

Behaviour review:
- Student email and student ID uniqueness are unchanged, but duplicates are now caught earlier in the terminal flow.
- The 8-digit student ID rule is documented as an MSSRB prototype input assumption because the provided source set confirms uniqueness but not an official Monash ID format.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 49 tests passed.
- After edits: `python -m unittest discover -s tests` -> 51 tests passed.

## 2026-04-29 Create-Room Guidance Polish Review

Scope:
- Updated admin create-room guidance to show fixed room type, allowed capacity range, and hourly price for `SMALL`, `MEDIUM`, and `LARGE`.
- Reworded the characteristics prompt to begin with `(Optional)`.

Behaviour review:
- Room capacity validation and fixed pricing rules are unchanged; the menu now explains the existing requirement before input.
- No CSV schema, seed data, service rule, or controller API was changed.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 49 tests passed.
- After edits: `python -m unittest discover -s tests` -> 49 tests passed.

## 2026-04-29 Admin UX Polish and Checkout Demo Seed Review

Scope:
- Added create-room example guidance before admin room-entry prompts.
- Reworded delete-room review as an explicit warning and safety check.
- Added a checked-in seed/demo CSV booking so admin check-out is testable without manually checking in a booking first; the current HD demo seed uses `BOOKING-DEMO-CHECKOUT`.
- Updated tracked demo CSV files and seed generation to keep account balance, booking, and transaction evidence aligned.

Behaviour review:
- Check-in timing, check-out rules, room deletion blocking, payment rules, package rules, and CSV schema are unchanged.
- This earlier slice's AUD 720.00 student-1 seed balance was superseded by the HD demo seed, where student 1 starts at AUD 800.00 with package-history evidence only.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 47 tests passed.
- After edits: `python -m unittest discover -s tests` -> 49 tests passed.

## 2026-04-29 Admin Terminal UX Repair Review

Scope:
- Repaired admin-facing terminal UX for room equipment updates, opening-hours updates, room deletion, booking review, check-in, check-out, no-show marking, and create-room field prompts.
- Replaced raw admin room/booking ID entry with numbered selection lists; booking lists are sorted from nearest to farthest from the current clock.
- Added confirmation before admin actions that mutate room, booking, deposit, refund, package, or transaction records.
- Hid internal package purchase IDs from the student history screen.

Behaviour review:
- Core room, booking, cancellation, no-show, package, deposit, and payment rules remain in services/controllers.
- Admin still cannot edit room prices, manage equipment inventory quantities, manage student accounts/passwords, or access external payment features.
- Declining an admin confirmation leaves CSV state unchanged because the service call is not made.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 43 tests passed.
- After edits: `python -m unittest discover -s tests` -> 47 tests passed.

## 2026-04-29 Terminal UX Repair Review

Scope:
- Repaired student-facing terminal UX for profile phone editing, room browse/filter, booking creation, cancellation, top-up retry, and package purchase confirmation.
- Added Australian phone validation/normalisation and dual date-format parsing.
- Added cancellation preview before mutation and documented the new flow in traceability, black-box tests, and diagrams.

Behaviour review:
- Core booking/payment business rules are unchanged: checkout remains side-effect free before confirmation, final confirmation still rechecks availability, and cancellation mutation still occurs only through `CancellationService.cancel_booking`.
- Phone numbers are now stored in normalised 10-digit Australian domestic form.
- Student booking and cancellation no longer require users to memorise room or booking IDs.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 37 tests passed.
- After edits: `python -m unittest discover -s tests` -> 43 tests passed.

## 2026-04-29 Diagram-Code Alignment Review

Scope:
- Aligned `diagrams/detailed_class_diagram.plantuml` and `diagrams/detailed_sequence_diagram.plantuml` with the current Python implementation.
- Added `docs/DIAGRAM_CODE_ALIGNMENT_AUDIT.md` and updated traceability/handoff documentation.

Behaviour review:
- No Python code, CSV schema, seed data, menu flow, or tests were changed.
- The class diagram now uses actual implementation stereotypes and names: services are `<<Service>>`, repositories are `<<Repository>>`, validators are `<<Validator>>`, `Role` replaces the old `AccountRole` label, `PackagePurchase` replaces `Package`, and `Deposit` replaces `EquipmentDeposit`.
- Unsupported guard methods for password reset/change, admin price editing, and equipment quantity management are intentionally not shown as supported UML use cases.
- The sequence diagram now follows the implemented room search, side-effect-free checkout quote, final availability recheck, internal funds/package/deposit/promo writes, and booking confirmation flow.

Remaining risks:
- PlantUML rendering tooling was not available locally, so the diagrams were reviewed as source text and the sequence fragment structure was checked with a local parser.
- Large-room late-cancellation threshold remains the existing documented requirement assumption and is unrelated to this diagram-only slice.

Code micro-tunes:
- None. Diagram drift was resolved by updating UML and documentation only.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 37 tests passed.
- After diagram/docs alignment: `python -m unittest discover -s tests` -> 37 tests passed.

## 2026-04-29 Comment/Docstring Review Summary

Scope:
- Added PEP-aligned module, class, method/function docstrings across the Python implementation.
- Added focused comments for non-obvious MSSRB rules and side effects, including CSV persistence, fixed room prices, calculated availability, checkout side-effect boundaries, package and promo constraints, equipment deposits, late-cancellation strikes, no-show handling, and unsupported features.
- Added brief test docstrings that describe the requirement being protected.
- Created `docs/CODE_COMMENTING_STANDARD.md` for team consistency.

Behaviour review:
- Documentation-only change. No business logic, public method names, CSV schemas, menu behaviour, validation rules, seed data, or tests were intentionally changed.
- Comments were written to reflect the current supported scope: Student/Admin roles only, internal funds only, CSV/text persistence only, no external payment gateway, no password reset/change, no admin price editing, no manual availability source of truth, and no equipment inventory quantity management.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 37 tests passed.
- After edits: `python -m unittest discover -s tests` -> 37 tests passed.
- `git diff --check` returned no whitespace errors; Git printed normal Windows LF-to-CRLF warnings.

## Verdict
READY AFTER MINOR FIXES

## Blocker Issues
None found in the implemented slice.

## High Issues
None found after the no-show/admin timing fix slice.

## Medium Issues
None found after the large-room rule confirmation slice.

## Low Issues
- Reference PDFs were not copied into `docs/reference/` to avoid adding binary coursework files to the Git repository. The exact external reference path is documented instead.

## Missing Tests
- No PlantUML rendering test; diagrams are source-aligned text files.
- Added coverage for no-show forfeiture, check-in timing guard, room deletion after past confirmed booking, demo package purchase/use seed evidence, checked-in checkout demo seed evidence, readable package-history labels, room filter parse messages, Australian phone validation, 8-digit student ID validation, registration field-level validation, dual date formats, renderer retry/back helpers, admin booking ordering, admin confirmation no-mutation, admin create-room guidance, admin field parsing, cancellation preview no-mutation, large-room 2-hour minimum duration, large-room 4-hour cancellation threshold, large-room no-show forfeiture, PBKDF2 password migration, hidden password prompts, admin-gated demo reset, CSV formula neutralisation, negative funds guardrails, atomic CSV replacement failure handling, boundary retry/back branches, service edge branches, validator partitions, and utility/security helpers; current suite has 108 tests after the 2026-05-12 coverage hardening slice.

## Unsupported or Outdated Features Detected
No unsupported roles, admin price editing, password reset/change, external payment, equipment inventory quantity management, or manual availability source-of-truth implementation detected.

## Diagram-Code Mismatch
Detailed class diagram now uses current implementation names rather than stale
initial labels, and its class stereotypes are BCE-rubric hardened to
`<<Boundary>>`, `<<Controller>>`, and `<<Entity>>`. Package names still expose
services, repositories, validators, and utilities as implementation layers.
Detailed sequence diagram uses CSV repository lifelines instead of database
symbols so it does not imply a forbidden database.

## README/Run Issues
README includes Windows, Mac, PyCharm, reset, test, troubleshooting, and seed credential instructions.

## Recommended Next Fix Order
1. Review and commit the current local security hardening slice if accepted.
2. Render PlantUML diagrams if PlantUML tooling is available locally.
3. Add any TA-specific scenario data requested during Week 12 prep.
4. Keep final GitLab push limited to the reviewed `main` commits.
