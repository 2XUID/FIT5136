# Agent Handoff

## 2026-05-22 AI Acknowledgement Restoration Slice

Timestamp: `2026-05-22 21:06:10 +10:00`

Current branch: `main`

Latest commit before this slice: `3cac753`

Latest commit after this slice: this slice commit; confirm with `git log --oneline -1` after commit.

Files changed:
- `docs/AI_ACKNOWLEDGEMENT.md`
- `README.md`
- `docs/HANDOFF.md`
- `docs/REVIEW.md`

Work completed:
- Restored `docs/AI_ACKNOWLEDGEMENT.md` as a portable, project-level AI assistance declaration.
- Replaced stale absolute local reference wording from the historical acknowledgement with repository-relative, submission-safe wording.
- Documented AI tool categories, usage boundaries, human accountability, academic-integrity limits, data/privacy handling, verification evidence, and remaining diagram-deliverable caution.
- Added a README pointer to the acknowledgement file.

Tests and checks run:
- `rg -n "^(<<<<<<<|=======|>>>>>>>)" .` -> no remaining conflict markers.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 112 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

Requirement decisions made:
- The acknowledgement is a transparency record only; it does not define requirements or override `docs/REQUIREMENTS_BASELINE.md`.
- The file does not claim current diagram files exist in the working tree; it explicitly states final diagrams must be checked separately.

Known issues:
- Missing/renamed diagram artefacts remain unresolved.
- `docs/HANDOFF.md` and `docs/REVIEW.md` are still the active repository file names rather than the prompt's `docs/AGENT_HANDOFF.md` and `docs/CODEX_REVIEW.md` names.

Next exact task:
- Stage and commit this documentation slice.

Next exact command:
```powershell
git add docs/AI_ACKNOWLEDGEMENT.md README.md docs/HANDOFF.md docs/REVIEW.md
```

## 2026-05-22 Demonstration Flow Guide Slice

Timestamp: `2026-05-22 20:52:28 +10:00`

Current branch: `main`

Latest commit before this slice: `a78226f`

Latest commit after this slice: this committed slice; run `git log --oneline -1` for the current hash.

Files changed:
- `docs/DEMO_FLOW_GUIDE.md`
- `README.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/HANDOFF.md`
- `docs/REVIEW.md`

Work completed:
- Added a marker-facing terminal demonstration flow guide that covers public, student, and admin workflows.
- Included distinct invalid-input examples where the same field can produce different error messages, including Australian phone number text, missing-leading-zero mobile, and invalid numeric format cases.
- Mapped the existing demo accounts to their best demonstration purpose and concluded no seed-account addition is needed for the requested coverage.
- Added a README pointer to the new guide and a traceability row for demonstration readiness.
- Preserved the pre-existing dirty `data/accounts.csv` runtime/student-registration change and did not stage or modify it.

Tests and checks run:
- `rg -n "^(<<<<<<<|=======|>>>>>>>)" .` -> no remaining conflict markers.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 112 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

Requirement decisions made:
- No seed service change was made because the current four seeded students plus admin cover the needed presentation states; new-student registration is demonstrated by creating a temporary account through the UI.
- The guide documents current no-show strike behaviour according to the repository baseline and tests.

Known issues:
- `data/accounts.csv` was already modified before this slice with a locally registered student row; leave it unstaged unless the user explicitly wants runtime data committed.
- Diagram and AI acknowledgement artefact readiness issues from the previous audit remain outside this slice.

Next exact task:
- Stage and commit the demonstration-flow documentation files, excluding the pre-existing `data/accounts.csv` runtime change.

Next exact command:
```powershell
git add docs/DEMO_FLOW_GUIDE.md README.md docs/TRACEABILITY_MATRIX.md docs/HANDOFF.md docs/REVIEW.md
```

## 2026-05-22 Merge Conflict Resolution Slice

Timestamp: `2026-05-22 20:35:10 +10:00`

Current branch: `main`

Latest commit before this slice: `97b08cd`

Merge head being resolved: `e569ebd`

Latest commit after this slice: not committed yet.

Files changed:
- `docs/HANDOFF.md`
- `docs/REVIEW.md`
- `docs/TRACEABILITY_MATRIX.md`
- `src/mssrb/boundary/student_menu.py`

Work completed:
- Audited the repository before editing and confirmed the worktree was in an unresolved merge state.
- Removed conflict markers from the three documentation files and the student wallet menu boundary file.
- Kept the explicit `choice is None or choice == WALLET_BACK_OPTION` guard in `StudentMenu._wallet()` because it preserves runtime behaviour and supports the prior static type narrowing fix.
- Preserved the richer traceability row documenting official `unittest` coverage and private diagnostics.
- Preserved local handoff/review history while accepting the remote committed wording for the static quality slice where the conflict was only status text.

Tests and checks run:
- `rg -n "^(<<<<<<<|=======|>>>>>>>)" .` -> no remaining conflict markers.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 112 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

Requirement decisions made:
- No booking, pricing, payment, role, persistence, package, promo, cancellation, admin, or CSV schema behaviour was changed.
- The repository still uses `docs/HANDOFF.md` and `docs/REVIEW.md`; missing expected submission names and diagram/AI acknowledgement artefacts remain separate readiness issues.

Known issues:
- Git still needs the resolved files staged and committed to complete the merge.
- `diagrams/` is absent while README/traceability still reference diagram deliverables.
- `docs/AI_ACKNOWLEDGEMENT.md` is absent.
- `AGENTS.md` is absent from the repository root; project instructions were supplied in chat for this session.

Next exact task:
- Stage the resolved merge files and create the merge commit.

Next exact command:
```powershell
git add docs/HANDOFF.md docs/REVIEW.md docs/TRACEABILITY_MATRIX.md src/mssrb/boundary/student_menu.py
```

## 2026-05-22 Private Security Scan Slice

Timestamp: `2026-05-22 19:08:01 +10:00`

Current branch: `main`

Latest commit before this slice: `81aeef5`

Latest commit after this slice: not committed; user requested final combined commit only.

Files changed:
- `docs/HANDOFF.md`
- `docs/REVIEW.md`
- `docs/TRACEABILITY_MATRIX.md`

Work completed:
- Ran a private security diagnostic from a temporary environment outside the repository.
- Full scan over `main.py`, `src`, and `tests` found 5 LOW/MEDIUM-confidence findings: 2 required seed password constants and 3 test fixture strings/arguments.
- Source-only scan over `main.py` and `src` found 2 LOW/MEDIUM-confidence findings, both in `src/mssrb/util/constants.py` for required demo credentials `Student123!` and `Admin1234!`.
- Confirmed the source findings align with the documented demo-account requirement in README and requirements baseline. They are deliberately visible assessment/demo credentials, while stored account data still uses salted PBKDF2 hashes.
- Found no production-code high-severity findings, no medium-severity findings, and no findings for shell/process injection, unsafe temporary files, insecure deserialisation, weak random usage, or database/external API usage.
- Added no project dependency, no tool configuration, no lock file, no suppression marker, and no submitted external-library requirement.
- Removed the temporary diagnostic environment, pip cache, and JSON output after verification.

Tests and checks run:
- Private full security diagnostic over `main.py`, `src`, and `tests` -> 5 LOW findings.
- Private source security diagnostic over `main.py` and `src` -> 2 LOW findings, both documented required demo credential constants.

Requirement decisions made:
- Demo credentials remain explicit because the assessment baseline requires marker-runnable seeded accounts and the README documents those credentials.
- No code obfuscation or tool-specific suppression comment was added just to silence the private diagnostic.
- Official project verification remains standard-library `unittest`; security diagnostics are private quality evidence only.

Known issues:
- This slice is intentionally uncommitted. It is stacked on top of the previous uncommitted private quality slices.
- Source-only security diagnostic still reports the two required seed password constants as LOW/MEDIUM-confidence findings.
- README/traceability still contain a separate diagram/AI acknowledgement deliverable mismatch from recent documentation-file renames/deletions; this remains outside the security scan slice.

Next exact task:
- Run final compile/regression/whitespace checks for the accumulated uncommitted quality slices, or start a separate documentation-readiness slice for the diagram/AI acknowledgement mismatch.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-05-22 Private Pylint Slice

Timestamp: `2026-05-22 19:02:25 +10:00`

Current branch: `main`

Latest commit before this slice: `81aeef5`

Latest commit after this slice: not committed; user requested final combined commit only.

Files changed:
- `src/mssrb/__init__.py`
- `src/mssrb/boundary/__init__.py`
- `src/mssrb/controller/__init__.py`
- `src/mssrb/entity/__init__.py`
- `src/mssrb/repository/__init__.py`
- `src/mssrb/service/__init__.py`
- `src/mssrb/util/__init__.py`
- `src/mssrb/validator/__init__.py`
- `src/mssrb/boundary/admin_menu.py`
- `src/mssrb/boundary/menu_renderer.py`
- `src/mssrb/boundary/terminal_app.py`
- line-ending normalisation only in already modified Python files from prior private quality slices
- `docs/HANDOFF.md`
- `docs/REVIEW.md`
- `docs/TRACEABILITY_MATRIX.md`

Work completed:
- Ran a private lint diagnostic from a temporary environment outside the repository.
- Initial full diagnostic over `main.py`, `src`, and `tests` reported 697 messages, dominated by test `protected-access`, line length, mixed line endings, duplicate-code, and argument-count style rules.
- Focused production-code cleanup on low-risk findings only: removed one unused local variable, preserved original exceptions with explicit `from exc`, removed extra trailing blank lines from package `__init__.py` files, and normalised mixed line endings introduced by recent patch edits.
- Re-ran source-only lint after cleanup. `main.py` and `src` now have zero fatal/error messages, zero unused-variable findings, zero missing-exception-chain findings, zero mixed-line-ending findings, and zero trailing-newline findings.
- Left broad style/refactor findings unresolved because they reflect existing terminal-menu line width, explicit retry/back branches, constructor/facade signatures, small package marker classes, duplicate CSV repository patterns, and the intentional `main.py` import after `sys.path` setup.
- Added no project dependency, no tool configuration, no lock file, and no submitted external-library requirement.
- Removed the temporary diagnostic environment and pip cache after verification.

Tests and checks run:
- Private full lint diagnostic over `main.py`, `src`, and `tests` -> 697 messages before cleanup.
- Private source lint diagnostic after cleanup over `main.py` and `src` -> 173 remaining convention/refactor messages only; selected true-issue codes `E`, `F`, `W0612`, `W0707`, `C0327`, and `C0305` -> 0.

Requirement decisions made:
- No runtime feature, role, persistence mechanism, external dependency, CSV schema, or user-facing workflow was changed.
- Official project verification remains standard-library `unittest`; lint diagnostics are private quality evidence only.
- No broad line-width, parameter-count, duplicate-code, or terminal-flow complexity refactor was made in this slice.

Known issues:
- This slice is intentionally uncommitted. It is stacked on top of the previous uncommitted private quality slices.
- Source-only lint still reports convention/refactor issues: line length, too-many-arguments/positional-arguments, duplicate-code, too-many-instance-attributes, too-many-return-statements, too-few-public-methods, too-many-locals, too-many-branches, and the intentional `main.py` wrong-import-position.
- README/traceability still contain a separate diagram/AI acknowledgement deliverable mismatch from recent documentation-file renames/deletions; this remains outside the lint slice.

Next exact task:
- Run final compile/regression/whitespace checks for the accumulated uncommitted quality slices, or start a separate documentation-readiness slice for the diagram/AI acknowledgement mismatch.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-05-22 Private Static Type Slice

Timestamp: `2026-05-22 18:51:41 +10:00`

Current branch: `main`

Latest commit before this slice: `81aeef5`

Latest commit after this slice: not committed; user requested final combined commit only.

Files changed:
- `src/mssrb/boundary/student_menu.py`
- `docs/HANDOFF.md`
- `docs/REVIEW.md`
- `docs/TRACEABILITY_MATRIX.md`

Work completed:
- Ran a private static type diagnostic from a temporary environment outside the repository.
- Found one production-code type narrowing issue in `StudentMenu._wallet()`: `renderer.option()` returns `int | None`, and the set-membership guard did not narrow `None` before using the value as a dictionary key.
- Replaced the set-membership guard with an explicit `choice is None or choice == WALLET_BACK_OPTION` check. Runtime menu behaviour is unchanged.
- Confirmed `main.py` and `src` now pass the source-only static type diagnostic with zero errors.
- Reviewed the full `tests` diagnostic separately: remaining findings are test-specific dynamic monkeypatch/fake-renderer/Optional fixture assertions, not production-code type errors.
- Added no project dependency, no tool configuration, no lock file, and no submitted external-library requirement.
- Removed the temporary diagnostic environment and pip cache after verification.

Tests and checks run:
- Initial private full diagnostic over `main.py`, `src`, and `tests` -> 410 errors, with only one production-code error and the remainder in dynamic tests.
- Private source diagnostic after the fix: `main.py` and `src` -> 0 errors, 0 warnings, 0 informations.
- `python -m unittest discover -s tests` -> 112 tests passed.

Requirement decisions made:
- No runtime feature, role, persistence mechanism, external dependency, CSV schema, or user-facing workflow was changed.
- Official project verification remains standard-library `unittest`; type diagnostics are private quality evidence only.
- Test-suite monkeypatch and fake renderer patterns were not rewritten for the private type checker because they are deliberate boundary-flow test fixtures.

Known issues:
- This slice is intentionally uncommitted. It is stacked on top of the previous uncommitted static-quality, dead-code, maintainability, and pytest-runner slices.
- Full private type checking of `tests` still reports dynamic-test-fixture noise; source code itself is clean under the source-only diagnostic.
- README/traceability still contain a separate diagram/AI acknowledgement deliverable mismatch from recent documentation-file renames/deletions; this remains outside the static type slice.

Next exact task:
- Continue the next private diagnostic slice, or start a separate documentation-readiness slice for the diagram/AI acknowledgement mismatch.

Next exact command:
```powershell
git status --short
```

## 2026-05-22 Private Pytest Runner Slice

Timestamp: `2026-05-22 18:43:45 +10:00`

Current branch: `main`

Latest commit before this slice: `81aeef5`

Latest commit after this slice: not committed; user requested final combined commit only.

Files changed:
- `docs/HANDOFF.md`
- `docs/REVIEW.md`
- `docs/TRACEABILITY_MATRIX.md`

Work completed:
- Ran private `pytest` automation from a temporary environment outside the repository against the existing standard-library `unittest` regression suite.
- Confirmed the direct `pytest tests` command does not match the project runner because the tests intentionally use `unittest discover -s tests` import-path behaviour for `test_utils`.
- Re-ran the private diagnostic with temporary `PYTHONPATH` entries for `tests` and `src`; no source, test, dependency, config, lock, or submitted runner file was changed.
- Reviewed the named black-box/regression areas and found the existing suite already covers booking rules, funds/package/promo rules, cancellation/refund/strike/ban rules, and related admin no-show/deposit paths.
- Removed the temporary diagnostic environment, pip cache, and generated `.pytest_cache` directory after verification.

Tests and checks run:
- `python -m unittest discover -s tests` -> 112 tests passed.
- Private diagnostic: temporary pytest runner with `PYTHONPATH=tests;src`, `python -m pytest -q tests --tb=short` -> 112 tests passed, 6 subtests passed.

Requirement decisions made:
- Official project tests remain `unittest` only to satisfy the Python standard-library assessment constraint.
- No pytest dependency, pytest config, or pytest-specific test syntax was added to the repository.
- No behaviour, CSV schema, role, payment, booking, cancellation, funds, or admin workflow changed in this slice.

Known issues:
- This slice is intentionally uncommitted. It is stacked on top of the previous uncommitted static-quality, dead-code, and maintainability slices.
- Direct private `pytest tests` collection requires an import-path override; this is not a submission issue because the official runner is `python -m unittest discover -s tests`.
- README/traceability still contain a separate diagram/AI acknowledgement deliverable mismatch from recent documentation-file renames/deletions; this remains outside the pytest runner slice.

Next exact task:
- Continue the next private diagnostic slice, or start a separate documentation-readiness slice for the diagram/AI acknowledgement mismatch.

Next exact command:
```powershell
git status --short
```

## 2026-05-22 Private Maintainability Metrics Slice

Timestamp: `2026-05-22 18:34:29 +10:00`

Current branch: `main`

Latest commit before this slice: `81aeef5`

Latest commit after this slice: not committed; user requested final combined commit only.

Files changed:
- `src/mssrb/service/room_service.py`
- `docs/HANDOFF.md`
- `docs/REVIEW.md`
- `docs/TRACEABILITY_MATRIX.md`

Work completed:
- Ran private maintainability metrics from a temporary environment outside the repository: cyclomatic complexity, maintainability index, raw SLOC/LOC, and Halstead.
- Reduced `RoomService.search_rooms()` from C-level complexity to A-level complexity by moving catalogue and availability checks into focused private helpers.
- Reduced `RoomService.validate_available()` from C-level complexity to A-level complexity by extracting active-booking iteration and the duplicate/room-conflict/student-overlap checks into focused private helpers.
- Preserved room search semantics, calculated availability, duplicate booking, room conflict, and student-overlap exception messages.
- Updated traceability rows for room filtering, calculated availability, and conflict detection to include the new service helper mapping.
- Added no project dependency, no tool configuration, no lock file, and no submitted external-library requirement.
- Removed the temporary diagnostic environment after verification.

Metrics after the slice:
- Full project average cyclomatic complexity -> A (`2.387650085763293`).
- `RoomService.search_rooms` -> A (`4`), down from C (`16`) before the refactor.
- `RoomService.validate_available` -> A (`3`), down from C (`13`) before the refactor.
- `RoomService` maintainability index -> A (`53.83`).
- Remaining C-level hotspots are concentrated in explicit terminal-menu flows plus `AdminService.check_out` and `BookingService.prepare_checkout`.
- `src/mssrb` raw totals -> LOC `8739`, LLOC `3958`, SLOC `5169`.

Tests and checks run:
- Private maintainability metrics over `main.py`, `src`, and `tests`.
- `python -m unittest discover -s tests -p "test_room_booking.py"` -> 15 tests passed.
- `python -m unittest discover -s tests -p "test_service_edges.py"` -> 15 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 112 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

Requirement decisions made:
- No runtime feature, role, persistence mechanism, external dependency, CSV schema, or user-facing workflow was changed.
- Terminal-menu C-level methods were left intact because their complexity mainly reflects explicit retry/back/confirmation branches required for marker-friendly terminal UX.
- No diagram update was made because current `HEAD` does not track diagram files; traceability was updated instead.

Known issues:
- This slice is intentionally uncommitted. It is stacked on top of the previous uncommitted static-quality and dead-code slices.
- README/traceability still contain a separate diagram/AI acknowledgement deliverable mismatch from recent documentation-file renames/deletions; this remains outside the metrics slice.

Next exact task:
- Continue the next private diagnostic slice, or start a separate documentation-readiness slice for the diagram/AI acknowledgement mismatch.

Next exact command:
```powershell
git status --short
```

## 2026-05-22 Private Dead-Code Slice

Timestamp: `2026-05-22 18:24:46 +10:00`

Current branch: `main`

Latest commit before this slice: `81aeef5`

Latest commit after this slice: not committed; user requested final combined commit only.

Files changed:
- `src/mssrb/boundary/student_menu.py`
- `docs/HANDOFF.md`
- `docs/REVIEW.md`
- `docs/TRACEABILITY_MATRIX.md`

Work completed:
- Ran a private dead-code diagnostic from a temporary environment outside the repository.
- Confirmed two student-boundary helper wrappers were no longer called by code or tests.
- Removed the unused `_print_booking_access_status()` and `_print_ban_record()` wrappers while keeping the still-used `_booking_access_rows()` and `_ban_record_row()` table-row helpers.
- Updated traceability so BAN-02 maps only to the implemented ban-status display helpers that remain in use.
- Added no project dependency, no tool configuration, no lock file, and no submitted external-library requirement.
- Removed the temporary diagnostic environment after verification.

Tests and checks run:
- Private dead-code diagnostic over `main.py`, `src`, and `tests` -> reported two unused student-boundary wrapper methods before the fix.
- Direct reference check for the removed method names after the fix -> no remaining references.
- Private dead-code diagnostic over `main.py`, `src`, and `tests` -> no findings after the fix.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 112 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

Requirement decisions made:
- No runtime feature, role, persistence mechanism, external dependency, CSV schema, or user-facing workflow was changed.
- No diagram update was made because current `HEAD` does not track diagram files and the removed methods were private boundary wrappers rather than implemented class/sequence flow changes.

Known issues:
- This slice is intentionally uncommitted. It is stacked on top of the previous uncommitted static-quality slice.
- README/traceability still contain a separate diagram/AI acknowledgement deliverable mismatch from recent documentation-file renames/deletions; this remains outside the dead-code slice.

Next exact task:
- Continue the next private diagnostic slice, or start a separate documentation-readiness slice for the diagram/AI acknowledgement mismatch.

Next exact command:
```powershell
git status --short
```

## 2026-05-22 Private Static Quality Slice

Timestamp: `2026-05-22 18:10:05 +10:00`

Current branch: `main`

Latest commit before this slice: `81aeef5`

Latest commit after this slice: this committed slice; run `git log --oneline -1` for the current hash.

Files changed:
- `main.py`
- `src/mssrb/app.py`
- `src/mssrb/boundary/admin_menu.py`
- `src/mssrb/boundary/menu_renderer.py`
- `src/mssrb/boundary/student_menu.py`
- `src/mssrb/boundary/terminal_app.py`
- `src/mssrb/controller/booking_controller.py`
- `src/mssrb/service/booking_service.py`
- `src/mssrb/util/constants.py`
- `src/mssrb/util/csv_utils.py`
- `src/mssrb/util/money.py`
- `src/mssrb/util/security.py`
- `tests/test_utils.py`
- `tests/test_utils_validators.py`
- `docs/HANDOFF.md`
- `docs/REVIEW.md`
- `docs/TRACEABILITY_MATRIX.md`

Work completed:
- Used a private static-quality diagnostic from a temporary environment outside the repository.
- Fixed unused imports in the student boundary.
- Normalised import ordering in source and shared test helper files while preserving the intentional repository-root `src` bootstrap imports for clean-clone execution.
- Added narrow boundary constants for filter menu choices, checkout choices, wallet choices, room-ID truncation, and strict `HH:MM` parsing.
- Replaced the wallet submenu branch chain with a local action dispatch table without changing menu labels or controller calls.
- Added no project dependency, no tool configuration, no lock file, and no submitted external-library requirement.

Tests and checks run:
- Private default lint diagnostic over `main.py`, `src`, and `tests` -> passed after fixes.
- Private import-order diagnostic over `main.py`, `src`, and `tests` -> passed after fixes.
- Private magic-number comparison diagnostic over `main.py`, `src`, and `tests` -> passed after fixes.
- Private complexity diagnostic still reports existing boundary-menu complexity in `AdminMenu.run`, `AdminMenu._check_out`, `StudentMenu.run`, `StudentMenu._collect_room_filters`, `StudentMenu._collect_booking_request`, and `TerminalApp._collect_room_filters`.
- Private full-format check was not applied because it would reflow many existing multiline blocks and create broad readability churn.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 112 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

Requirement decisions made:
- No new runtime feature, role, persistence mechanism, external dependency, CSV schema, or user-facing workflow was introduced.
- The post-bootstrap imports in `main.py` and `tests/test_utils.py` remain intentional because the project is run from the repository root without package installation.
- No diagram update is required because no public class/method relationship, sequence flow, or supported behaviour changed.

Known issues:
- Boundary menu methods remain above the strict complexity threshold because they preserve explicit terminal retry/back/confirmation flows. A future refactor can extract small boundary helper methods, but that is not required for this lint/readability slice.
- README and traceability still reference tracked diagram/AI acknowledgement files that were removed or renamed by recent documentation commits; this was detected during audit but left for a separate documentation-readiness slice.

Next exact task:
- Start a separate documentation-readiness slice for the diagram and AI acknowledgement mismatch if requested.

Next exact command:
```powershell
git status --short
```

## 2026-05-22 Mermaid Class Diagram Audit And Layout Cleanup

Current branch: `main`

Files changed:
- `docs/AGENT_HANDOFF.md`

External artefacts updated:
- `C:\Users\Qr140\Desktop\diagrams\detailed_class_diagram.mmd`
- `C:\Users\Qr140\Desktop\diagrams\detailed_class_diagram.svg`
- `C:\Users\Qr140\Desktop\diagrams\detailed_class_diagram.pdf`

Work completed:
- Audited the detailed class diagram against the Assignment 3 Part A criteria, final handover rubric, current requirements baseline, implementation classes, CSV schema, and Mermaid render output.
- Fixed Mermaid rendering defects where class member type separators rendered as literal `#58`/`#59` text instead of `:`/`;`.
- Escaped stereotype mentions in notes so `<<Entity>>`, `<<Boundary>>`, and `<<Controller>>` render correctly.
- Replaced enum `<<enumeration>>` markers with course-compliant `<<Entity>>` stereotypes while keeping enum literal blocks visible.
- Reduced line clutter by converting class-specific notes to standalone notes, removing duplicate direct menu/controller and service/clock arrows already represented by typed fields, and using dotted dependency arrows for controller/service wiring.
- Tightened transient DTO relationships for `CheckoutQuote` and `CancellationOutcome` with explicit multiplicities and labels.

Verification:
- Mermaid CLI render to SVG, PDF, and PNG passed for the updated class diagram.
- Static Mermaid endpoint/stereotype check: 60 classes, 107 relationships, 0 invalid endpoints, 0 unsupported stereotypes.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 112 tests passed.

Residual risk:
- Mermaid still has limited automatic routing controls, so some service/domain lines remain visually close. The updated file avoids non-semantic note connector lines and duplicate arrows, but PlantUML or Lucid remains better for fully manual orthogonal routing.

Next exact command:
```powershell
npx -y @mermaid-js/mermaid-cli -i "C:\Users\Qr140\Desktop\diagrams\detailed_class_diagram.mmd" -o "$env:TEMP\detailed_class_diagram_check.svg"
```

## 2026-05-19 Lucid Detailed Class Diagram Completion

Current branch: `main`

Files changed:
- `docs/AGENT_HANDOFF.md`

External artefact updated:
- Lucidchart document `b7c6792a-ff1a-4cdc-95e3-e445ab8d8d2f`, page `Codex Detail Class Diagram`.

Work completed:
- Added missing detailed class diagram dependency connectors in Lucidchart using the existing PlantUML as the source of truth.
- Preserved the existing Lucid class blocks; no image/PDF/SVG import was used.

Verification:
- Re-read the live Lucid page from the browser session.
- Confirmed 72 blocks and 118 connector lines on the Lucid page.
- Confirmed the PlantUML source also parses to 118 relationships, with 0 missing relationships in Lucid.
- Confirmed dashed dependency labels `calculates` and `creates` are present.

Tests:
- Not run; no application code changed.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-05-19 Mermaid Diagram Conversion Slice

Timestamp: `2026-05-19 13:39:24 +10:00`

Current branch: `main`

Latest commit before this slice: `fe56ee3`

Latest commit after this slice: not committed yet.

Files changed by this slice:
- `diagrams/detailed_class_diagram.mmd`
- `diagrams/detailed_sequence_diagram.mmd`
- `diagrams/detailed_sequence_diagram_V2.mmd`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/AGENT_HANDOFF.md`

Work completed:
- Added Mermaid equivalents for the current project detailed class diagram and detailed sequence diagram.
- Added a separate Mermaid conversion for `C:\Users\Qr140\Desktop\detailed_sequence_diagram_V2.plantuml` so the V2 source is preserved instead of being silently merged with the project sequence source.
- Preserved the PlantUML feature branches and relationships in Mermaid syntax, including search/availability, booking request validation, checkout preparation, package/promo/equipment paths, final confirmation writes, class packages, methods, notes, enums, and CSV-ID relationships.
- Kept the original PlantUML files unchanged.
- Updated traceability so the Mermaid artifacts are listed alongside the PlantUML sources.

Tests and checks run:
- `npx -y @mermaid-js/mermaid-cli@11.12.0 -i diagrams/detailed_sequence_diagram.mmd -o $env:TEMP\detailed_sequence_diagram.svg --quiet` -> passed.
- `npx -y @mermaid-js/mermaid-cli@11.12.0 -i diagrams/detailed_sequence_diagram_V2.mmd -o $env:TEMP\detailed_sequence_diagram_V2.svg --quiet` -> passed.
- `npx -y @mermaid-js/mermaid-cli@11.12.0 -i diagrams/detailed_class_diagram.mmd -o $env:TEMP\detailed_class_diagram.svg --quiet` -> passed.
- Element coverage sanity check -> passed with 26/26 project sequence lifelines, 25/25 V2 sequence lifelines, and 60/60 class/enum blocks present in the Mermaid copies.

Known issues:
- Mermaid class-member labels use Mermaid-safe escapes such as `#58` for colons so the diagram renders while retaining the original type/signature content.
- The project sequence Mermaid copy omits manual activation bars because Mermaid rejects branch-local deactivation patterns that PlantUML accepts. Message order, alternatives, loops, and feature paths are preserved.
- No Python code or CSV data changed, so the unit suite was not rerun for this diagram-only slice.

Next exact task:
- Review the rendered Mermaid outputs or source `.mmd` files and commit the diagram/docs slice if accepted.

Next exact command:
```powershell
git diff --stat
```

## 2026-05-18 Detailed Sequence Diagram Absolute PlantUML Pass

Timestamp: `2026-05-18 19:44:21 +10:00`

Current branch: `main`

Latest commit before this slice: `c39e337`

Latest commit after this slice: not committed yet.

Files changed by this slice:
- `diagrams/detailed_sequence_diagram.plantuml`
- `docs/DETAILED_SEQUENCE_DIAGRAM_HD_AUDIT.md`
- `docs/CODEX_REVIEW.md`
- `docs/AGENT_HANDOFF.md`

Work completed:
- Hardened `diagrams/detailed_sequence_diagram.plantuml` as the final PlantUML source deliverable for the A2 "Book Available Room" scenario.
- Preserved the confirmed requirement baseline: Student/Admin only, CSV repositories, internal funds only, package/promo/equipment rules, checkout review before confirmation, no mutation before confirmation, and final recheck before writes.
- Reworked the booking request loop so date, start time, duration, full-slot window, and package eligibility alternatives follow `StudentMenu._collect_booking_request()` order.
- Added explicit `transaction:Transaction` creation and transaction repository messages for package-hour usage, room payment, equipment deposit hold, and promo discount audit rows.
- Added missing repository return messages for room details, availability checks, promo eligibility, deposit persistence, booking persistence, and transaction persistence.
- Updated the sequence audit from "HD-safe pending render" to "Absolute HD-safe at PlantUML source level."

Tests and checks run:
- Custom PlantUML block-balance check for `box`/`group`/`alt`/`opt`/`loop` -> passed.
- PlantUML `-checksyntax` using the local jar -> passed.
- Unsupported actor/feature scan for databases, external payment/bank/gateway actors, extra roles, password reset/change, room price editing, equipment quantity, email/notification services -> passed.

Known issues:
- PNG/image rendering is intentionally not part of this slice because the requested deliverable is the PlantUML source file.
- Other uncommitted files were already present in the working tree before this slice and were not reverted.

Next exact task:
- Review `diagrams/detailed_sequence_diagram.plantuml` source and commit only the accepted diagram/docs changes if desired.

Next exact command:
```powershell
git diff -- diagrams/detailed_sequence_diagram.plantuml
```

## 2026-05-18 Detailed Sequence Diagram HD-Safety Slice

Timestamp: `2026-05-18 19:29:19 +10:00`

Current branch: `main`

Latest commit before this slice: `c39e337`

Latest commit after this slice: not committed yet.

Files changed by this slice:
- `diagrams/detailed_sequence_diagram.plantuml`
- `docs/DETAILED_SEQUENCE_DIAGRAM_HD_AUDIT.md`
- `docs/AGENT_HANDOFF.md`

Work completed:
- Re-audited the detailed sequence diagram against A3 Task 2, the final sequence-diagram rubric, the A2 "Book Available Room" scenario, the current requirements baseline, the detailed class diagram, and the implemented student room-search/checkout flow.
- Reworked the sequence lifelines to use object-instance labels, layer grouping, and implementation names such as `student_account_id`.
- Corrected the boundary validation flow so `StudentMenu` calls `BookingController` validation facades instead of implying direct UI ownership of `BookingValidator`.
- Replaced misleading optional error fragments with mutually exclusive alternatives where an error stops the current checkout path.
- Preserved the core checkout rule: no booking, balance, package, deposit, promo, or transaction mutation occurs before final confirmation and the final `prepare_checkout(...)` recheck.
- Added a compact HD audit report recording the evidence base, risks, corrections, and residual render-only limitation.

Tests and checks run:
- Custom PlantUML block-balance check for `alt`/`opt`/`loop`/`box`/`ref` -> passed.
- Unsupported actor/feature grep for database/payment/bank/extra roles/password/price/quantity terms -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 112 tests passed.

Known issues:
- Superseded by the `2026-05-18 Detailed Sequence Diagram Absolute PlantUML Pass` entry above. The source now passes PlantUML `-checksyntax`; PNG/image rendering is intentionally not part of the PlantUML-source deliverable.
- Other uncommitted files were already present in the working tree before this slice and were not reverted.

Next exact task:
- Use the newer handoff entry above as the current sequence-diagram status.

Next exact command:
```powershell
git diff -- diagrams/detailed_sequence_diagram.plantuml
```

## 2026-05-18 Detailed Class Diagram HD-Safety Slice

Timestamp: `2026-05-18 19:24:01 +10:00`

Current branch: `main`

Latest commit before this slice: `c39e337`

Latest commit after this slice: not committed yet.

Files changed:
- `diagrams/detailed_class_diagram.plantuml`
- `docs/CODEX_REVIEW.md`
- `docs/AGENT_HANDOFF.md`

Work completed:
- Hardened the detailed class diagram after a strict A3 Task A1 audit while keeping the current requirement baseline unchanged.
- Added the missing `CheckoutService.calculate_quote(..., package_usages: tuple[PackageUsage, ...] = ())` parameter so the class diagram maps to the implemented checkout quote calculation.
- Added implemented, requirement-relevant `StudentMenu` operations for room searching, checkout request/review, cancellation review, numbered booking display, and focused history views.
- Tightened `MenuRenderer.prompt_value()` and `prompt_secret()` signatures to match the generic parser API in code.
- Added a `PackageUsage` to `PackagePurchase` dependency so package-ID deduction traceability is visible in the class relationships.
- Changed the main student/room/booking associations to show implementation navigability for CSV-ID references and documented that persisted relationships are CSV-ID based, not direct in-memory object ownership.
- Clarified that enum blocks intentionally use UML enum notation without class stereotypes, technical exception classes are intentionally omitted, and the diagram follows the current 13 May no-show/confirm-show clarification recorded in the project baseline.

Tests and checks run:
- Custom PlantUML/source-alignment check -> passed for 60 diagram elements.
- `python -m compileall .` -> passed.
- `python -m unittest discover -s tests` -> 112 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warning only.

Requirement decisions made:
- No new business requirement decision. This slice preserves the current documented baseline: no-show and late cancellation both count as conduct strikes, and admin confirm-show correction removes the linked no-show strike/ban effect while leaving financial audit rows append-only.
- Diagram abstraction decision: added only methods and relationships that are implemented and requirement-relevant; pure formatting helpers, private CSV row mappers, and technical exception classes remain omitted.

Known issues:
- Local `plantuml` rendering remains unavailable in this environment, so final visual layout/export must still be checked in a PlantUML-enabled environment.

Next exact task:
- Render `diagrams/detailed_class_diagram.plantuml` and visually inspect package layout, line crossings, and final export readability.

Next exact command:
```powershell
git diff --stat
```

## 2026-05-16 Student Main-Menu Ban Notice Slice

Timestamp: `2026-05-16 18:47:21 +10:00`

Current branch: `main`

Latest commit before this slice: `32c6c88`

Latest commit after this slice: not committed yet.

Files changed:
- `src/mssrb/boundary/student_menu.py`
- `tests/test_boundary_flows.py`
- `README.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/CODEX_REVIEW.md`
- `docs/AGENT_HANDOFF.md`

Work completed:
- Added a short `Booking access: BANNED until YYYY-MM-DD.` notice on the student main menu when the logged-in student has an active booking ban.
- Kept the normal student main menu unchanged when no active ban exists.
- Reused the existing active-ban helper so the displayed banned-until date stays consistent with profile and Wallet & History tables.
- Updated boundary-flow coverage for both normal and banned main-menu rendering.
- Updated README, black-box plan, and traceability for the new main-menu ban notice.

Tests run and results:
- `python -m unittest discover -s tests -p "test_boundary_flows.py"` -> 13 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- `python -m unittest discover -s tests` -> 112 tests passed.

Requirement decisions made:
- The main-menu notice is intentionally short and only names booking access, because banned students can still view profile, wallet/history, and existing records.
- No ban, strike, eligibility, or booking business rule changed.

Known issues:
- Changes are intentionally uncommitted.
- PlantUML rendering was not run because no class/method signatures changed.

Next exact task:
- Review the uncommitted diff and commit this focused UI notice slice if accepted.

Next exact command:
```powershell
git diff --stat
```

## 2026-05-16 Student Table Formatting Slice

Timestamp: `2026-05-16 14:36:46 +10:00`

Current branch: `main`

Latest commit before this slice: `0f2a534`

Latest commit after this slice: not committed yet.

Files changed:
- `src/mssrb/boundary/student_menu.py`
- `tests/test_boundary_flows.py`
- `README.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/CODEX_REVIEW.md`
- `docs/AGENT_HANDOFF.md`
- `diagrams/detailed_class_diagram.plantuml`

Work completed:
- Added `StudentMenu._print_table()` for dependency-free ASCII table formatting.
- Converted Account Profile details to a two-column table.
- Converted Wallet & History summary to a two-column table.
- Converted student booking history, money history, package usage, and strikes/bans history to aligned tables.
- Preserved the previous student ban visibility requirement by keeping ban status, reason, start date, expiry date, and booking-access reactivation date visible in the new tables.
- Updated boundary-flow tests, README, black-box test plan, traceability, review, handoff, and class diagram source.

Tests run and results:
- `C:\Users\enosh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m unittest discover -s tests -p "test_boundary_flows.py"` -> 13 tests passed after code/test updates.
- `C:\Users\enosh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m unittest discover -s tests` -> 112 tests passed.
- `C:\Users\enosh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

Requirement decisions made:
- Table formatting is implemented with standard Python string width calculation only; no external formatting library was added.
- Previous ban-detail visibility is retained but rendered in table form instead of separate `Label: value` lines.

Known issues:
- Python 3.13 verification is blocked in this shell because `python` and `py` are not on PATH; the bundled runtime is Python 3.12.13.
- PlantUML rendering was not run locally.

Next exact task:
- Commit this focused student table-formatting slice if final status remains clean apart from intended files.

Next exact command:
```powershell
git status --short
```

## 2026-05-16 Student Ban Visibility Slice

Timestamp: `2026-05-16 14:19:24 +10:00`

Current branch: `main`

Latest commit before this slice: `b77842d`

Latest commit after this slice: not committed yet.

Files changed:
- `src/mssrb/boundary/student_menu.py`
- `tests/test_boundary_flows.py`
- `README.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/CODEX_REVIEW.md`
- `docs/AGENT_HANDOFF.md`
- `diagrams/detailed_class_diagram.plantuml`

Work completed:
- Added student-visible active booking-ban details in profile and Wallet & History.
- Added full ban-record output in the student strikes/bans history view.
- Ban displays now include booking status, ban status, ban reason, ban start date, ban expiry date, and booking-access reactivation date.
- Kept the existing booking-ban rules unchanged; this slice is presentation and documentation only.
- Updated black-box test plan, traceability, README, review, handoff, and the detailed class diagram source.

Tests run and results:
- `python -m unittest discover -s tests -p "test_boundary_flows.py"` could not run because `python` is not on PATH in this shell.
- `C:\Users\enosh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m unittest discover -s tests -p "test_boundary_flows.py"` -> 13 tests passed.
- `C:\Users\enosh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m unittest discover -s tests` -> 112 tests passed.
- `C:\Users\enosh\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

Requirement decisions made:
- Student-facing ban visibility must include reason and booking reactivation date, not only a banned-until summary.
- Existing ban expiry/reactivation uses the ban `end_date`; no new persistence field was added.

Known issues:
- Python 3.13 verification is blocked in this shell because `python` and `py` are not on PATH; the bundled runtime is Python 3.12.13.
- PlantUML rendering was not run locally.

Next exact task:
- Commit this focused student ban visibility slice if final status remains clean apart from intended files.

Next exact command:
```powershell
git status --short
```

## 2026-05-16 Detailed Class Diagram Compaction Slice

Timestamp: `2026-05-16 11:42:14 +10:00`

Current branch: `main`

Latest commit before this slice: `d5ff044`

Latest commit after this slice: not committed yet.

Files changed:
- `diagrams/detailed_class_diagram.plantuml`
- `docs/DIAGRAM_CODE_ALIGNMENT_AUDIT.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/AGENT_HANDOFF.md`

Work completed:
- Reworked the detailed class diagram from a near-full code inventory into a client-requirement mapped design diagram.
- Rechecked the diagram against the local Week 5, Week 6, A3 Part A, A3 final rubric, A2 initial diagram, current requirements baseline, and the detailed-class-diagram GPT review guide.
- Removed pure terminal label/format/prompt helpers and repository private row-mapper methods from the visible class method lists.
- Restored dependency-injection `__init__()` signatures on boundary, controller, service, repository, `AppContext`, and `FixedClock` classes so private dependency attributes map clearly to constructor injection.
- Added a legend note explaining that Python entity/dataclass fields are accessed directly, so the diagram shows implemented properties and mutators instead of inventing Java-style getter/setter methods.
- Kept real implementation classes, including `EquipmentBundle`, while clarifying that it models one unlimited additional-equipment bundle rather than inventory or selectable items.
- Moved transient DTOs into a separate `Transient DTOs` package with notes explaining that `CheckoutQuote` and `CancellationOutcome` are not persisted and are marked `<<Entity>>` only because the course stereotype set is BCE-only.
- Added a legend note explaining why service, repository, validator, and utility support classes are shown as technical `<<Controller>>` classes under the assessment's restricted stereotype set.
- Changed `Room` to `OpeningHours` and `Booking` to optional `Deposit` relationships to composition.
- Preserved the current no-show conduct-strike rule from the 13 May clarification and documented that it is the current baseline, not an outdated requirement.
- Stopped drawing module-level utility functions such as `security.py` and `csv_utils.py` as fake classes; summarized them in a utility note instead.

Tests and checks run:
- PlantUML constructor sanity check -> passed (`@startuml`/`@enduml`, note/legend balance, allowed stereotypes, required constructor signatures, required composition links, and removed-helper checks).
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 112 tests passed.

Requirement decisions made:
- No new business requirement decision. This slice follows the current baseline that no-show and late cancellation both count as conduct strikes.
- Diagram abstraction decision: dependency-injection constructors are retained because they evidence the architecture and composition-root mapping. Entity constructors, pure formatting helpers, and private CSV row conversion helpers remain omitted because they do not add client-requirement meaning.
- Accessor/mutator decision: do not invent getters/setters that are not in the Python implementation. Public entity fields, implemented derived properties, and actual mutators such as `Student.update_phone()` remain visible.

Known issues:
- PlantUML rendering was not run because no local `plantuml` command is installed.

Next exact task:
- Visually render the PlantUML diagram in an environment with PlantUML installed before final submission.

Next exact command:
```powershell
git diff --stat
```

## 2026-05-16 NEWBIE20 Package-Hours Clarification Slice

Timestamp: `2026-05-16 11:01:44 +10:00`

Current branch: `main`

Latest commit before this slice: `d5ff044`

Latest commit after this slice: not committed yet.

Files changed:
- `src/mssrb/service/booking_service.py`
- `tests/test_funds_package_promo.py`
- `docs/REQUIREMENTS_BASELINE.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `README.md`
- `diagrams/detailed_sequence_diagram.plantuml`
- `docs/AGENT_HANDOFF.md`
- `docs/CODEX_REVIEW.md`

Work completed:
- Implemented the tutor forum clarification for `NEWBIE20` and bookable package hours.
- `BookingService.prepare_checkout()` now rejects `NEWBIE20` when the current checkout would apply package hours.
- Preserved the existing rule that any completed first booking, including a package-paid first booking without promo, makes `NEWBIE20` unavailable for later bookings.
- Added regression coverage for trying `NEWBIE20` with package hours on the first booking and then trying `NEWBIE20` after a package-paid first booking.
- Updated requirement baseline, traceability, black-box plan, README wording, and sequence diagram package/promo flow.

Tests and checks run:
- `python -m unittest discover -s tests -p "test_funds_package_promo.py"` -> 11 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- `python -m unittest discover -s tests` -> 112 tests passed.

Requirement decisions made:
- Source decision: tutor forum clarification reported on 16 May 2026 is treated as a current tutor/client requirement update.
- Rule interpretation: package-hour payment and `NEWBIE20` are mutually exclusive when package hours would actually be applied to the checkout. A first booking completed with package hours still counts as the student's first booking, so later `NEWBIE20` use is rejected by the existing first-booking eligibility check.

Known issues:
- Changes are uncommitted at this point.
- PlantUML rendering was not run; sequence source was updated manually for the changed package/promo branch.

Next exact task:
- Review the diff, then commit this rule slice if accepted.

Next exact command:
```powershell
git diff --stat
```

## 2026-05-16 AGENT_HANDOFF Merge Conflict Resolution

Timestamp: `2026-05-16 10:14:12 +10:00`

Current branch: `main`

Latest commit before this slice: `f0ba059`

Latest commit after this slice: pending merge commit.

Files changed:
- `docs/AGENT_HANDOFF.md`
- `docs/TRACEABILITY_MATRIX.md`
- `src/mssrb/boundary/menu_renderer.py`
- `tests/test_utils_validators.py`

Work completed:
- Resolved the merge conflict in `docs/AGENT_HANDOFF.md`.
- Preserved the incoming `2026-05-16 Strict HH:MM Time Input Validation Slice` entry.
- Preserved the local `2026-05-15 Student Booking Shortcut Adjustment` entry.
- Preserved the local `2026-05-15 Student Wallet and History Menu Slice` entry.
- Kept the remote strict `HH:MM` terminal time parsing change and its regression test.
- Kept the local student menu wallet/history and booking shortcut changes already committed in `f0ba059`.

Tests and checks run:
- `python -m unittest discover -s tests -p "test_utils_validators.py"` -> 7 tests passed.
- `python -m unittest discover -s tests -p "test_boundary_flows.py"` -> 13 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 111 tests passed.

Requirement decisions made:
- No new requirement decision. This slice only reconciles local and remote implementation/documentation history.

Known issues:
- PlantUML rendering was not run because no diagram source changed in this conflict resolution.

Next exact task:
- Stage the resolved conflict file and complete the merge commit.

Next exact command:
```powershell
git add docs/AGENT_HANDOFF.md
```

## 2026-05-16 Strict HH:MM Time Input Validation Slice

Timestamp: `2026-05-16 03:48:09 +10:00`

Current branch: `lucas`

Latest commit before this slice: `fd1a65e`

Latest commit after this slice: not committed yet.

Files changed:
- `src/mssrb/boundary/menu_renderer.py`
- `tests/test_utils_validators.py`
- `docs/AGENT_HANDOFF.md`
- `docs/TRACEABILITY_MATRIX.md`

Work completed:
- Tightened `parse_required_time()` so terminal start-time input must use the documented `HH:MM` format.
- Added a regression test proving values with seconds, such as `10:30:45`, are rejected with the existing HH:MM validation message.
- Updated traceability evidence for the renderer input-validation helper.

Tests and checks run:
- `python3 -m unittest discover -s tests -p "test_utils_validators.py"` -> 7 tests passed.
- `python3 -m compileall -q main.py src tests` -> passed.
- `python3 -m unittest discover -s tests` -> 111 tests passed.
- `python -m compileall -q main.py src tests` -> not run because `python` is not installed in this local shell; use `python3`.

Requirement decisions made:
- No new requirement decision. This keeps terminal input aligned with the existing prompt and error wording.

Known issues:
- PlantUML rendering is not needed because no class relationship or sequence flow changed.

Next exact task:
- Review the small diff, then commit this validation slice if accepted.

Next exact command:
```powershell
git diff --stat
```

## 2026-05-15 Student Booking Shortcut Adjustment

Timestamp: `2026-05-15 21:13:14 +10:00`

Current branch: `main`

Latest commit before this slice: `fd1a65e`

Latest commit after this slice: not committed per current user instruction.

Files changed by this slice:
- `src/mssrb/boundary/student_menu.py`
- `tests/test_boundary_flows.py`
- `README.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/AGENT_HANDOFF.md`
- `docs/CODEX_REVIEW.md`

Work completed:
- Added `View bookings` to the student main menu directly after `Make booking`.
- Shifted `Cancel booking`, `Wallet & History`, and `Log out` to the new student menu positions 5, 6, and 7.
- Removed the direct `View bookings` item from the `Wallet & History` submenu to avoid duplicate navigation.
- Updated boundary tests for the new main-menu numbering and wallet submenu option count.
- Updated README, black-box plan, and traceability so marker-facing documentation matches the visible menu.

Tests and checks run:
- `python -m unittest discover -s tests -p "test_boundary_flows.py"` -> 13 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- `python -m unittest discover -s tests` -> 111 tests passed.

Requirement decisions made:
- Kept `View bookings` as a top-level student action because it is a frequent post-booking confirmation path and belongs near `Make booking`.
- Kept `Wallet & History` for financial/package/conduct views. The full activity summary still prints bookings as part of the existing combined report, but the direct booking-list shortcut now lives on the main menu.

Known issues:
- Changes are intentionally uncommitted.
- Runtime CSV changes are present in `data/accounts.csv`, `data/packages.csv`, and `data/transactions.csv`; they appear to be application/demo data mutations and were not intentionally edited for this UI slice.

Next exact task:
- Review the uncommitted diff. If accepted later, stage only the source/test/doc files intended for the UI slice and avoid staging unrelated runtime CSV changes unless explicitly wanted.

Next exact command:
```powershell
git diff --stat
```

## 2026-05-15 Student Wallet and History Menu Slice

Timestamp: `2026-05-15 18:36:55 +10:00`

Current branch: `main`

Latest commit before this slice: `fd1a65e`

Latest commit after this slice: not committed per current user instruction.

Files changed:
- `src/mssrb/boundary/student_menu.py`
- `tests/test_boundary_flows.py`
- `README.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/TRACEABILITY_MATRIX.md`
- `diagrams/detailed_class_diagram.plantuml`
- `docs/AGENT_HANDOFF.md`
- `docs/CODEX_REVIEW.md`

Work completed:
- Replaced the student main-menu items `Add funds`, `Purchase small-room package`, and `View history and status` with a single `Wallet & History` entry.
- Added `StudentMenu._wallet()` so students can see balance, total remaining small-room package hours, booking status, add funds, purchase packages, view bookings, view money history, view package usage, view strikes/bans, or print the full activity summary from one place.
- Split the old combined `_history()` output into focused print helpers for bookings, money history, package usage, and conduct history.
- Updated boundary tests for the new main-menu numbering and wallet submenu dispatch.
- Updated README, black-box plan, traceability, and detailed class diagram so the marker-facing docs match the visible menu.

Tests and checks run:
- `python -m unittest discover -s tests -p "test_boundary_flows.py"` -> 13 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- `python -m unittest discover -s tests` -> 111 tests passed.

Requirement decisions made:
- Chose `Wallet & History` instead of plain `Wallet` because the submenu contains financial actions plus bookings, package usage, and strike/ban history. Plain `Wallet` would hide non-financial status information.
- No business-rule change. Funds, packages, bookings, strikes, and bans still flow through existing controllers and services.

Known issues:
- Changes are intentionally uncommitted.
- PlantUML rendering was not run; the class diagram source was updated manually for the new boundary methods.

Next exact task:
- Review the uncommitted wallet-menu diff. If accepted later, stage only the listed changed files and commit without pushing unless explicitly requested.

Next exact command:
```powershell
git diff --stat
```

## 2026-05-15 Booking Prompt Immediate Validation Slice

Timestamp: `2026-05-15 18:12:36 +10:00`

Current branch: `main`

Latest commit before this slice: `85bc640`

Latest commit after this slice: not committed per user instruction.

Files changed:
- `src/mssrb/boundary/student_menu.py`
- `tests/test_boundary_flows.py`
- `docs/AGENT_HANDOFF.md`
- `docs/CODEX_REVIEW.md`

Work completed:
- Moved booking start date/time validation earlier in `StudentMenu._collect_booking_request()` so a same-day past start time is rejected immediately after the start-time prompt, before duration is requested.
- Moved the small-room package eligibility check into the package yes/no prompt loop so selecting package hours for medium/large rooms displays `Package hours can only be used for small room bookings.` immediately and lets the student choose again.
- Added focused boundary regression coverage for immediate past-start validation and immediate non-small-room package rejection.
- Fixed two existing current-main boundary regressions discovered during verification: long room IDs in room results are shortened for stable terminal display, and student package-history labels include the package ID required by current package deduction transparency tests.

Tests and checks run:
- `python -m unittest discover -s tests -p "test_boundary_flows.py"` -> 13 tests passed.
- `python -m unittest discover -s tests -p "test_funds_package_promo.py"` -> 10 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- `python -m unittest discover -s tests` -> 111 tests passed.

Requirement decisions made:
- No new requirement decision. This slice changes validation timing only; business rules remain enforced by existing service/controller paths.

Known issues:
- Changes are intentionally uncommitted.
- PlantUML rendering was not run because no class/method relationship or sequence-flow source changed.

Next exact task:
- Review the uncommitted diff. If accepted later, stage only the changed source/test/doc files and commit without pushing unless explicitly requested.

Next exact command:
```powershell
git diff --stat
```

## 2026-05-13 Main Merge Conflict Resolution

Timestamp: `2026-05-13`

Current branch: `main`

Latest commit before this slice: local `0bcc064`, incoming merge side `4efd4f3`

Latest commit after this slice: not committed.

Files changed:
- `docs/AGENT_HANDOFF.md`
- `docs/CODEX_REVIEW.md`
- `docs/TRACEABILITY_MATRIX.md`
- `src/mssrb/repository/strike_repository.py`

Work completed:
- Resolved the in-progress merge conflict that blocked commit.
- Preserved the business-flow package/no-show conduct changes.
- Preserved the incoming Sarah ban-status merge documentation and admin create-room required-field traceability.
- Reconciled `StrikeRepository.add_strike()` documentation with the broader conduct-strike rule while keeping no-show strike removal and active-ban rollback methods.

Tests and checks run:
- Line-start conflict-marker scan -> no conflict markers found.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- `python -m unittest discover -s tests` -> 111 tests passed.

Requirement decisions made:
- No new requirement decision; this slice reconciles conflicting edits from already-recorded decisions.

Known issues:
- PlantUML rendering was not run.
- Merge is not committed yet.

Next exact task:
- Stage resolved conflict files, review the final staged diff, then commit only if approved.

Next exact command:
```powershell
git status --short
```

## 2026-05-13 Business-Flow Package and No-Show Slice

Timestamp: `2026-05-13 14:36:14 +10:00`

Current branch: `main`

Latest commit before this slice: `0bcc064`

Latest commit after this slice: not committed per user request.

Files changed:
- `README.md`
- `diagrams/detailed_class_diagram.plantuml`
- `diagrams/detailed_sequence_diagram.plantuml`
- `docs/AGENT_HANDOFF.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/CODEX_REVIEW.md`
- `docs/CODE_COMMENTING_STANDARD.md`
- `docs/DIAGRAM_CODE_ALIGNMENT_AUDIT.md`
- `docs/REQUIREMENTS_BASELINE.md`
- `docs/TRACEABILITY_MATRIX.md`
- `src/mssrb/app.py`
- `src/mssrb/boundary/admin_menu.py`
- `src/mssrb/boundary/student_menu.py`
- `src/mssrb/controller/admin_controller.py`
- `src/mssrb/controller/student_controller.py`
- `src/mssrb/entity/ban.py`
- `src/mssrb/entity/enums.py`
- `src/mssrb/entity/package.py`
- `src/mssrb/entity/strike.py`
- `src/mssrb/repository/strike_repository.py`
- `src/mssrb/service/admin_service.py`
- `src/mssrb/service/booking_service.py`
- `src/mssrb/service/cancellation_service.py`
- `src/mssrb/service/checkout_service.py`
- `src/mssrb/service/conduct_service.py`
- `src/mssrb/service/package_service.py`
- `src/mssrb/util/constants.py`
- `tests/test_boundary_flows.py`
- `tests/test_cancellation_admin.py`
- `tests/test_funds_package_promo.py`
- `tests/test_service_edges.py`

Work completed:
- Made package checkout transparent: `PackageService.plan_usage()` computes oldest-first package-hour use without mutation, `CheckoutQuote` carries per-package usage, checkout displays package IDs/hours, and final confirmation records which package IDs were consumed.
- Confirmed package deduction rule in software: package hours apply only to small rooms, one booking hour uses one package hour, oldest purchased package rows are consumed first, and multiple package rows may be combined.
- Changed no-show handling so admin-recorded no-show creates one `NO_SHOW` conduct strike and can trigger the same three-strike 90-day booking ban as late cancellation.
- Added admin confirm-show correction: a `NO_SHOW` booking can be restored to `CONFIRMED`, the linked no-show strike is removed, and any active ban is removed when fewer than three conduct strikes remain.
- Kept no-show financial rows append-only during confirm-show correction and documented that decision.
- Updated README, requirements baseline, traceability, black-box plan, code-commenting standard, diagram audit notes, detailed class diagram, detailed sequence diagram, and Codex review.

Tests and checks run:
- `python -m unittest discover -s tests -p "test_funds_package_promo.py"` -> 10 tests passed.
- `python -m unittest discover -s tests -p "test_service_edges.py"` -> 15 tests passed.
- `python -m unittest discover -s tests -p "test_cancellation_admin.py"` -> 29 tests passed.
- `python -m unittest discover -s tests -p "test_boundary_flows.py"` -> 13 tests passed.
- `python -m unittest discover -s tests` -> 110 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

Requirement decisions made:
- 12-hour packages are consumed oldest first by package purchase time and package ID; multiple package records may be combined for one small-room booking.
- No-show and late cancellation now share the conduct-strike pool for the three-strike ban rule.
- Admin confirm-show correction rolls back conduct status/strike/ban only; financial audit rows remain as traceable historical entries.

Known issues:
- PlantUML rendering was not run in this environment.
- Changes are intentionally uncommitted because the user requested no commit yet.

Next exact task:
- Review the uncommitted diff, then stage/commit only this slice if accepted.

Next exact command:
```powershell
git diff --stat
```

## 2026-05-13 Sarah Ban Status Merge-Conflict Resolution

Timestamp: `2026-05-13 23:21:10 +10:00`

Current branch: `Sarah_ban_status`

Latest commit before this slice: `7e590eb`

Latest commit after this slice: pending merge commit.

Files changed:
- `docs/AGENT_HANDOFF.md`
- `docs/CODEX_REVIEW.md`
- `docs/TRACEABILITY_MATRIX.md`
- `src/mssrb/boundary/student_menu.py`
- plus merge updates from `origin/main` into `Sarah_ban_status`

Work completed:
- Fetched latest remote refs and created an isolated worktree so the dirty `main` worktree was not touched.
- Merged `origin/main` into `Sarah_ban_status`.
- Resolved conflicts in handoff/review/traceability docs and `StudentMenu` imports.
- Preserved Sarah branch UI work for enhanced admin/student room and booking option displays.
- Preserved latest `origin/main` controller/service/repository/doc updates.
- Combined traceability rows so admin create-room required fields remain documented while retaining latest `AdminController.sorted_bookings` mapping from main.

Tests and checks run:
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 109 tests passed.

Requirement decisions made:
- Room name, building, and location remain required admin create-room fields.
- Characteristics remain optional.
- No unsupported role, database, external payment, password reset/change, admin price editing, manual availability, or equipment inventory behaviour was added.

Known issues:
- PlantUML rendering was not run.
- The separate main worktree still contains the earlier uncommitted business-flow changes and was intentionally left untouched.

Next exact task:
- Stage resolved merge files, commit the merge on `Sarah_ban_status`, then push if approved/required for the GitLab MR.

Next exact command:
```powershell
git status --short
```

## 2026-05-13 Dead-Code Readiness Slice

Timestamp: `2026-05-13 12:22:21 +10:00`

Current branch: `main`

Latest commit before this slice: `cbdcff2`

Latest commit after this slice: current commit; run `git log --oneline -1` for the final self-hash.

Files changed:
- `src/mssrb/entity/equipment.py`
- `src/mssrb/service/booking_service.py`
- `src/mssrb/service/room_service.py`
- `src/mssrb/util/constants.py`
- `src/mssrb/util/money.py`
- `tests/test_utils_validators.py`
- `docs/AGENT_HANDOFF.md`
- `docs/CODEX_REVIEW.md`

Work completed:
- Ran a private dead-code diagnostic from a temporary environment outside the repository.
- Triaged the findings manually with direct `rg` reference checks.
- Kept the central constants rather than deleting requirement values: money formatting now uses the central currency constant, the fixed additional-equipment bundle dataclass defaults to the central bundle/deposit constants, and active booking checks use one enum-based active-status constant.
- Added focused regression assertions for the fixed additional-equipment bundle defaults.
- Added no project dependency, no lock/config file, and no submitted external-library requirement.
- Removed the temporary diagnostic environment before staging.

Tests and checks run:
- Private dead-code diagnostic over `main.py src tests` -> no remaining findings after the slice.
- `python -m unittest discover -s tests -p "test_utils_validators.py"` -> 7 tests passed.
- `python -m unittest discover -s tests -p "test_room_booking.py"` -> 15 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 108 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

Requirement decisions made:
- No new runtime feature, role, persistence mechanism, external dependency, CSV schema, or user-facing workflow was introduced.
- The reported constants represent confirmed business concepts, so connecting them to existing code is safer than removing them as dead code.
- No diagram or traceability update is required because no public class/method relationship, sequence flow, requirement status, or visible behaviour changed.

Known issues:
- PlantUML rendering was not run in this slice.
- Root `__pycache__` remains ignored generated Python cache output and is not part of the submitted project.

Next exact task:
- Recheck status, then stage and commit only the intended source/test/doc files.

Next exact command:
```powershell
git status --short
```

## 2026-05-13 Private Type-Check Slice

Timestamp: `2026-05-13 11:49:10 +10:00`

Current branch: `main`

Latest commit before this slice: `d100db4`

Latest commit after this slice: pending commit; run `git log --oneline -1` after committing for the final self-hash.

Files changed:
- `src/mssrb/boundary/admin_menu.py`
- `src/mssrb/boundary/student_menu.py`
- `src/mssrb/boundary/terminal_app.py`
- `tests/test_boundary_flows.py`
- `docs/AGENT_HANDOFF.md`
- `docs/CODEX_REVIEW.md`

Work completed:
- Used a private type-checking diagnostic in a temporary `.typecheck-venv`.
- Fixed source-level boundary typing drift where terminal dictionaries had known shapes but were annotated as generic `dict[str, object]`.
- Added local `cast(...)` calls at established boundary handoff points for room filters, checkout requests, cancellation previews, and admin create-room review values.
- Narrowed admin check-out prompt values before assigning them to `bool`, `Decimal`, and `str` locals.
- Annotated scripted renderer test double message lists.
- Added no project dependency, no type-checker config, and no submitted external-library requirement.
- Removed `.typecheck-venv` and `.mypy_cache` before staging.

Tests and checks run:
- Private type check: `main.py src` -> `Success: no issues found in 64 source files`.
- Private type check: adjusted `main.py src tests` diagnostic excluding the duplicate `tests/test_utils.py` helper path -> `Success: no issues found in 73 source files`.
- Unadjusted private type check over `main.py src tests` still reports only `test_utils` top-level helper import resolution; this is caused by the current `unittest discover` helper import style and was not treated as source signature drift.
- `py -3.13 -m compileall -q main.py src tests` -> passed.
- `py -3.13 -m unittest discover -s tests` -> 108 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

Requirement decisions made:
- Type-check tooling is private diagnostic evidence only and is not part of the submitted Python standard-library application.
- No new runtime feature, role, persistence mechanism, external dependency, CSV schema, or business rule was introduced.
- No diagram update is required because no implemented class/method/relationship or sequence flow changed; only boundary value narrowing was added.

Known issues:
- PlantUML rendering was not run in this slice.
- The official `unittest` helper import style intentionally keeps `from test_utils import MSSRBTestCase`; the unadjusted type checker sees that helper as an untyped external-style import.

Next exact task:
- Recheck status, then stage and commit only the intended source/test/doc files.

Next exact command:
```powershell
git status --short
```

## 2026-05-13 Private Static Lint Slice

Timestamp: `2026-05-13 11:22:09 +10:00`

Current branch: `main`

Latest commit before this slice: `43fb461`

Latest commit after this slice: pending commit; run `git log --oneline -1` after committing for the final self-hash.

Files changed:
- `main.py`
- `src/mssrb/service/room_service.py`
- `src/mssrb/service/seed_service.py`
- `tests/test_boundary_flows.py`
- `tests/test_funds_package_promo.py`
- `tests/test_service_edges.py`
- `tests/test_utils.py`
- `docs/AGENT_HANDOFF.md`
- `docs/CODEX_REVIEW.md`

Work completed:
- Used a private static-lint diagnostic in a temporary virtual environment.
- Ran the private static lint check over `main.py`, `src`, and `tests`, then fixed the reported unused imports/variables.
- Left the intentional `src` path bootstrap imports in `main.py` and `tests/test_utils.py` unchanged because they support clean-clone execution without package installation.
- Added no project dependency, no `pyproject.toml`, no lint configuration, and no submitted external-library requirement.
- Removed the temporary virtual environment and lint cache after the diagnostic run.

Tests run and results:
- Private static lint command over `main.py`, `src`, and `tests` -> found import-order warnings for intentional bootstrap imports, with unused-symbol findings fixed.
- `py -3.13 -m compileall -q main.py src tests` -> passed.
- `py -3.13 -m unittest discover -s tests` -> 108 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

Requirement decisions made:
- The private static-lint tool is white-box/static-quality evidence only; the official submitted verification remains Python 3.13 standard-library `unittest`.
- Import-order warnings are intentionally accepted only where the repository-root execution bootstrap requires `sys.path` setup before importing `mssrb`.

Known issues:
- PlantUML rendering was not run in this slice.
- Static-lint checks do not replace functional, black-box, or coverage evidence.

Next exact task:
- Recheck Git status, then stage and commit only the intended source/test/doc files.

Next exact command:
```powershell
git status --short
```

## 2026-05-12 Coverage Test-Hardening Slice

Timestamp: `2026-05-12 16:45:32 +10:00`

Current branch: `main`

Latest commit before this slice: `14fae9c`

Latest commit after this slice: pending commit; run `git log --oneline -1` after committing for the final self-hash.

Files changed:
- `src/mssrb/service/room_service.py`
- `tests/test_boundary_flows.py`
- `tests/test_service_edges.py`
- `tests/test_utils_validators.py`
- `docs/AGENT_HANDOFF.md`
- `docs/CODEX_REVIEW.md`
- `docs/TRACEABILITY_MATRIX.md`

Work completed:
- Added focused `unittest` coverage for terminal boundary flows, service/repository edge cases, validators, utility helpers, security helpers, and the fixed additional-equipment bundle entity.
- Used `pytest-cov` only as a private coverage diagnostic. No external dependency, `pyproject.toml`, `uv.lock`, `.python-version`, `.coverage`, `.coverage-venv`, `.pytest_cache`, or `htmlcov` artifact is intended for Git.
- Improved `RoomService.validate_available()` by checking exact duplicate bookings before the broader same-room overlap guard, so duplicate attempts now raise the more specific duplicate-booking error.
- Confirmed the official submitted suite remains `unittest` and standard-library-only.

Tests run and results:
- `python -m unittest discover -s tests` -> 108 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- Private diagnostic: `.\.coverage-venv\Scripts\python -m pytest tests --cov=src/mssrb --cov-report=term-missing` -> 108 tests passed, `TOTAL 2953 0 100%`.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warning only.

Requirement decisions made:
- Coverage tooling is local diagnostic evidence only and is not part of the submitted application or official dependency set.
- Duplicate-booking detection is a business-rule clarification, not a new feature; it keeps the existing prevention rule but improves the error specificity.

Known issues:
- PlantUML rendering was not run in this slice.
- Coverage is statement coverage for the requested private command; it does not replace black-box manual testing or code review.

Next exact task:
- Re-run final status checks, stage only the intended code/test/doc files, and commit the coverage hardening slice if accepted.

Next exact command:
```powershell
git status --short
```

## 2026-05-12 Duplicate Code Audit

Timestamp: `2026-05-12 12:21:04 +10:00`

Current branch: `main`

Latest commit before this slice: `38fb3d9`

Latest commit after this slice: pending commit; run `git log --oneline -1` for the final self-hash.

Files changed:
- `src/mssrb/service/cancellation_service.py`
- `diagrams/detailed_class_diagram.plantuml`
- `docs/AGENT_HANDOFF.md`
- `docs/CODEX_REVIEW.md`
- `docs/DIAGRAM_CODE_ALIGNMENT_AUDIT.md`
- `docs/TRACEABILITY_MATRIX.md`

Work completed:
- Rechecked the implementation against the tutor duplicate-code clarification.
- Ran an exact duplicate-method AST scan; no fully duplicated methods were found.
- Identified a business-rule duplication risk in `CancellationService`: preview and commit paths repeated booking ownership/status/future validation, late-cancellation calculation, refund calculation, package-hour restoration calculation, and held-deposit lookup.
- Added a transient `CancellationOutcome` dataclass so preview and commit paths share one calculated result instead of copying rule logic.
- Added `_cancellation_outcome()` and `_held_deposit_for()` private helpers to keep cancellation calculation and held-deposit lookup in one place.
- Updated the detailed class diagram to include `CancellationOutcome` and the new private helper methods.

Tests run and results:
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests -p "test_cancellation_admin.py"` -> 27 tests passed.
- `python -m unittest discover -s tests` -> 73 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- Exact duplicate-method AST scan -> 0 exact duplicate methods.

Requirement decisions made:
- Duplicate-code cleanup focused on business-rule duplication, not repeated UI wording or test scenario data.
- `CancellationOutcome` is transient calculation state, like `CheckoutQuote`; it is not persisted and does not change CSV schemas.

Known issues:
- PlantUML rendering was not run because local PlantUML tooling is unavailable.

Next exact task:
- Run full tests, check whitespace, stage, and commit this duplicate-code cleanup.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-05-12 Magic Number and God-Class Audit

Timestamp: `2026-05-12 12:13:59 +10:00`

Current branch: `main`

Latest commit before this slice: `800f1dd`

Latest commit after this slice: `38fb3d9`

Files changed:
- `src/mssrb/boundary/admin_menu.py`
- `src/mssrb/boundary/menu_renderer.py`
- `src/mssrb/entity/time_slot.py`
- `src/mssrb/service/booking_service.py`
- `src/mssrb/service/cancellation_service.py`
- `src/mssrb/service/room_service.py`
- `src/mssrb/util/constants.py`
- `src/mssrb/validator/account_validator.py`
- `src/mssrb/validator/booking_validator.py`
- `docs/AGENT_HANDOFF.md`
- `docs/CODEX_REVIEW.md`

Work completed:
- Rechecked current business-rule numbers against the tutor magic-number clarification.
- Kept UI strings, error text, and docstrings readable instead of replacing explanatory text such as `3 weeks`, `0.5-hour increments`, or `8 digits` with vague wording.
- Added named constants for repeated rule/calculation values: days per week, hours per day, minutes/seconds per hour, student ID length, password minimum length, and booking duration increment.
- Replaced logic-level bare values in duration increment checks, booking-window second conversion, cancellation hour conversion, weekly opening-hour loops, and time-slot minute conversion.
- Updated active-future-booking-limit text to use `ACTIVE_FUTURE_BOOKING_LIMIT` so logic and message stay aligned if the confirmed limit changes.
- Rechecked God-class risk using class LOC, method count, branch count, constructor dependencies, project imports, and layer-leak scans.
- Confirmed no typical God class exists: boundary classes remain UI-focused, services own business rules, repositories own CSV persistence, and validators own validation.

Tests run and results:
- `python -m compileall -q main.py src tests` -> passed.
- `python -m unittest discover -s tests` -> 73 tests passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- Static God-class scan found the largest classes are `AdminMenu`, `StudentMenu`, `SeedService`, and `TerminalApp`; these are large-class risks but do not mix UI, business rules, validation, and persistence in one class.

Requirement decisions made:
- Magic-number fixes apply to code logic and calculations, not explanatory UI/docstring text.
- `ACTIVE_FUTURE_BOOKING_LIMIT` remains the confirmed booking limit source of truth; the current value is 3.
- No God-class refactor was applied because the remaining large classes are role-specific boundary/demo-data classes and a broad split would be risky without changing behaviour.

Known issues:
- `AdminMenu`, `StudentMenu`, and `SeedService` are still relatively large. They are acceptable for this submission because their responsibilities are separated by layer, but future polish could split terminal submenus if time allows.
- PlantUML rendering was not run because local PlantUML tooling is unavailable.

Next exact task:
- Stage and commit the magic-number constants and audit documentation slice.

Next exact command:
```powershell
git status --short
```

## 2026-05-12 Python Formatting and Indentation Audit

Timestamp: `2026-05-12 11:56:10 +10:00`

Current branch: `main`

Latest commit before this slice: `e28ee40`

Latest commit after this slice: `800f1dd`

Files changed:
- `src/mssrb/boundary/admin_menu.py`
- `src/mssrb/boundary/student_menu.py`
- `src/mssrb/boundary/terminal_app.py`
- `src/mssrb/service/admin_service.py`
- `src/mssrb/service/booking_service.py`
- `src/mssrb/service/room_service.py`
- `src/mssrb/service/seed_service.py`
- `tests/test_room_booking.py`
- `docs/AGENT_HANDOFF.md`
- `docs/CODEX_REVIEW.md`

Work completed:
- Rechecked the project against the tutor formatting clarification for indentation, syntax, class/method/if/loop layout, and consistent Python formatting.
- Confirmed Python files parse correctly through `compileall` and AST parsing.
- Confirmed no tab characters, trailing whitespace, non-4-space indentation levels, or Python lines longer than 120 characters remain under `main.py`, `src/`, or `tests/`.
- Reflowed long function calls, conditional expressions, imports, list comprehensions, and demo seed transaction calls without changing behaviour.

Tests run and results:
- `python -m compileall -q main.py src tests` -> passed.
- Custom Python formatting audit over 71 Python files -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.
- `python -m unittest discover -s tests` -> 73 tests passed.

Requirement decisions made:
- No business requirement changed. This was a formatting/readability polish slice only.
- No external formatter or dependency was added; checks used Python standard-library parsing plus Git whitespace checks.

Known issues:
- There is no project-level formatter configuration file such as `pyproject.toml`; the repository now follows the checked Python style manually.

Next exact task:
- Stage and commit this formatting slice.

Next exact command:
```powershell
git status --short
```

## 2026-05-12 Admin Controller Dependency Self-Check

Timestamp: `2026-05-12 11:39:29 +10:00`

Current branch: `main`

Latest commit before this slice: `c4567d3`

Latest commit after this slice: `e28ee40`

Files changed:
- `src/mssrb/app.py`
- `src/mssrb/controller/admin_controller.py`
- `src/mssrb/service/admin_service.py`
- `diagrams/detailed_class_diagram.plantuml`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/CODEX_REVIEW.md`
- `docs/DIAGRAM_CODE_ALIGNMENT_AUDIT.md`
- `docs/AGENT_HANDOFF.md`

Work completed:
- Re-ran the tutor design-quality self-check for class responsibility, dependency fan-out, controller/service boundaries, and diagram coupling.
- Confirmed no `mssrb.repository` imports remain under `src/mssrb/controller` or `src/mssrb/boundary`.
- Confirmed boundary code no longer reaches through `booking_controller.booking_service`, `booking_controller.cancellation_service`, or `admin_controller.admin_service`.
- Removed the remaining avoidable `AdminController -> RoomService` dependency by moving admin room listing behind `AdminService.list_rooms()`.
- Updated the detailed class diagram so `AdminController` depends only on `AdminService`.

Tests run and results:
- `python -m unittest discover -s tests` -> 73 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- Static dependency audit after the slice showed `AdminController init_deps=1 deps=[admin_service]`.

Requirement decisions made:
- No business requirement changed. The slice is a design-quality refactor only.
- `AdminService` remains the admin-facing use-case owner for room management and booking status workflows.

Known issues:
- PlantUML rendering was not run because local PlantUML tooling is unavailable.
- `BookingService` and `CancellationService` remain intentionally broader orchestration services because checkout/cancellation require coordinated CSV writes across booking, funds, package, promo, deposit, conduct, and room availability rules.

Next exact task:
- Run final whitespace/status checks and commit this design-quality slice.

Next exact command:
```powershell
git diff --check
```

## 2026-05-11 Low-Coupling Design Refactor

Timestamp: `2026-05-11 21:15:52 +10:00`

Current branch: `main`

Latest commit before this slice: `b903b36`

Latest commit after this slice: current `refactor(design): reduce controller coupling` commit; run `git log --oneline -1` for the final self-hash.

Files changed:
- `src/mssrb/app.py`
- `src/mssrb/boundary/student_menu.py`
- `src/mssrb/boundary/admin_menu.py`
- `src/mssrb/controller/admin_controller.py`
- `src/mssrb/controller/booking_controller.py`
- `src/mssrb/controller/room_controller.py`
- `src/mssrb/controller/student_controller.py`
- `src/mssrb/repository/strike_repository.py`
- `src/mssrb/service/admin_service.py`
- `src/mssrb/service/booking_service.py`
- `src/mssrb/service/cancellation_service.py`
- `src/mssrb/service/conduct_service.py`
- `src/mssrb/service/room_service.py`
- `diagrams/detailed_class_diagram.plantuml`
- `diagrams/detailed_sequence_diagram.plantuml`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/CODEX_REVIEW.md`
- `docs/DIAGRAM_CODE_ALIGNMENT_AUDIT.md`
- `docs/AGENT_HANDOFF.md`
- `tests/test_cancellation_admin.py`

Work completed:
- Reviewed the current post-merge implementation against the 11 May tutor design-quality clarification about low coupling, maintainability, and scalable class design.
- Removed direct controller-to-repository dependencies from `RoomController` and `StudentController`.
- Moved room details retrieval behind `RoomService.room_details()`.
- Added `BookingController` validation/cancellable-booking facade methods so `StudentMenu` no longer reaches into nested service internals.
- Added `AdminController.sorted_bookings()` so `AdminMenu` no longer reaches into `AdminService.clock`.
- Added `ConductService` as the single owner for late-cancellation strikes, booking bans, active-ban validation, lazy ban expiry, and strike-window counting.
- Updated `BookingService` and `CancellationService` to use `ConductService` for conduct rules.
- Updated class/sequence diagrams and traceability evidence for the reduced coupling.
- Replaced several test assertions that reached through controller service internals with direct repository reads from the temporary test data directory.

Tests run and results:
- `python -m unittest discover -s tests` -> 73 tests passed during implementation.
- `python -m compileall -q main.py src tests` -> passed during implementation.
- Static import audit confirmed no repository imports remain in `src/mssrb/controller` or `src/mssrb/boundary`.
- Sequence fragment balance check -> passed.

Requirement decisions made:
- No business requirement changed. This was an implementation-design refactor only.
- `ConductService` is accepted as a real domain service because strikes and bans are a confirmed conduct subdomain, not speculative infrastructure.

Known issues:
- PlantUML rendering was not run because local PlantUML tooling is unavailable.
- Boundary classes are still large because they own terminal interaction flows, but business rules remain outside the boundary layer.

Next exact task:
- Run final full verification, then commit this coherent low-coupling design slice.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-05-11 Post-Merge Update Review and Cleanup

Timestamp: `2026-05-11 17:29:51 +10:00`

Current branch: `main`

Latest commit before this slice: `7b1aa1f`

Latest commit after this slice: this cleanup commit; run `git log --oneline -1` for the final hash.

Files changed:
- `src/mssrb/boundary/student_menu.py`
- `tests/test_csv_repository.py`
- `docs/CODEX_REVIEW.md`
- `docs/AGENT_HANDOFF.md`

Work completed:
- Reviewed the commit range starting at `0c99ffd` (`Merge origin/main preserving local data state`) through `7b1aa1f`.
- Also reviewed adjacent current-delta commit `3f8e97a` because it was new after the previous audited baseline.
- Confirmed the post-merge Sarah UI changes only affect student room-result rendering and do not alter booking, pricing, availability, package, promo, deposit, cancellation, ban, role, payment, or persistence business rules.
- Confirmed the atomic CSV write change remains standard-library-only and CSV/text-only.
- Removed committed trailing whitespace from `StudentMenu._print_room_results()`.
- Removed the extra EOF blank line from `tests/test_csv_repository.py`.
- Added this dated review record to `docs/CODEX_REVIEW.md`.

Tests run and results:
- `python -m unittest discover -s tests` -> 73 tests passed before cleanup.
- `python -m compileall -q main.py src tests` -> passed before cleanup.
- `git diff --check 0c99ffd^1..HEAD` -> failed before cleanup on committed whitespace defects.
- `python -m unittest discover -s tests` -> 73 tests passed after cleanup.
- `python -m compileall -q main.py src tests` -> passed after cleanup.
- `git diff --check` -> passed after cleanup with normal Windows LF-to-CRLF warnings only.

Requirement decisions made:
- No new requirement decision was needed. The reviewed updates remain inside the confirmed terminal, Python 3.13, standard-library-only, CSV/text persistence scope.

Known issues:
- PlantUML rendering was not run in this review because local PlantUML tooling is still unavailable.
- The committed range check will only be fully clean after this cleanup is committed.

Next exact task:
- Commit this post-merge cleanup slice.

Next exact command:
```powershell
git status --short
```

## 2026-05-11 CSV Atomic Write Security Slice

Timestamp: `2026-05-11 10:54:54 +10:00`

Current branch: `main`

Latest commit before this slice: `41961f5`

Files changed:
- `src/mssrb/repository/csv_repository.py`
- `tests/test_csv_repository.py`
- `docs/CODEX_REVIEW.md`
- `docs/AGENT_HANDOFF.md`

Work completed:
- Completed the mandated repository/source audit before editing code.
- Confirmed the worktree started clean on `main`.
- Located all requested local reference documents except `FIT5136_Class_Diagram.plantuml`; `docs/reference/` is not present.
- Ran a repository-wide security-oriented review focused on terminal entrypoints, CSV persistence, account authentication, funds, booking, cancellation, admin status workflows, and unsupported-feature guardrails.
- Replaced direct CSV overwrite in `CsvRepository.write_rows()` with same-directory temporary-file writing and `os.replace()` so interrupted writes are less likely to corrupt existing CSV state.
- Added a regression test proving a failed replacement leaves the original CSV intact and removes the temporary file.

Tests run and results:
- `python -m unittest discover -s tests` -> 72 tests passed before edits.
- `python -m compileall -q main.py src tests` -> passed before edits.
- `git diff --check` -> passed before edits.
- `python -m unittest discover -s tests -p "test_csv_repository.py"` -> 1 test passed after edit.
- `python -m unittest discover -s tests` -> 73 tests passed after edit.
- `python -m compileall -q main.py src tests` -> passed after edit.
- `git diff --check` -> passed after edit with normal Windows LF-to-CRLF warnings only.

Requirement decisions made:
- Atomic CSV replacement is a local persistence-integrity improvement only; it does not add a database, external dependency, API, or unsupported workflow.
- Existing unsupported-feature guard methods for password reset/change, admin price editing, and equipment quantity management remain rejection-only.

Known issues:
- PlantUML rendering has not been run in this session.
- `docs/reference/` remains absent; external reference documents were read from the local assignment folder.

Next exact task:
- Commit the coherent CSV atomic-write security slice if clean.

Next exact command:
```powershell
git status --short
```

## 2026-05-09 HD Demo Data Seed Slice

Current branch: `main`

Files changed:
- `src/mssrb/service/seed_service.py`
- `tests/test_funds_package_promo.py`
- `tests/test_cancellation_admin.py`
- `data/*.csv`
- `README.md`
- `docs/REQUIREMENTS_BASELINE.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/AGENT_HANDOFF.md`

Work completed:
- Replaced stale fixed-date demo activity with relative-date reset data generated through existing entities and repositories.
- Added `student3@student.monash.edu` for admin check-out/no-show demos and `student4@student.monash.edu` for cancellation/ban-activation demos.
- Seeded package-history, multiple-package consumption, cancellation-decline, on-time cancellation, live third-strike ban trigger, active ban, checked-in checkout, small/medium/large no-show, deposit, transaction, strike, ban, and profile-phone evidence.
- Regenerated tracked CSV demo data using `SeedService.reset_data(include_demo_activity=True)`.
- Documented the reset-before-demo requirement for the live late-cancellation ban trigger.

Verification:
- `python -m unittest discover -s tests -p "test_funds_package_promo.py"` -> 10 tests passed.
- `python -m unittest discover -s tests -p "test_cancellation_admin.py"` -> 27 tests passed.
- `python -m unittest discover -s tests` -> 72 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with normal Windows LF-to-CRLF warnings only.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-05-04 Security Review Resumption

Timestamp: `2026-05-04 13:20:28 +10:00`

Current branch: `main`

Latest commit before this resumption: `6ff6867`

Files changed in this resumption:
- `docs/CODEX_REVIEW.md`
- `docs/AGENT_HANDOFF.md`

Recovered uncommitted slice reviewed:
- `src/mssrb/util/security.py`
- `src/mssrb/service/auth_service.py`
- `src/mssrb/boundary/menu_renderer.py`
- `src/mssrb/boundary/terminal_app.py`
- `src/mssrb/service/funds_service.py`
- `src/mssrb/util/csv_utils.py`
- `src/mssrb/repository/account_repository.py`
- `src/mssrb/repository/room_repository.py`
- `src/mssrb/repository/deposit_repository.py`
- `src/mssrb/repository/strike_repository.py`
- `src/mssrb/repository/transaction_repository.py`
- `tests/test_auth.py`
- `tests/test_funds_package_promo.py`
- `data/accounts.csv`
- `README.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/TRACEABILITY_MATRIX.md`
- `diagrams/detailed_class_diagram.plantuml`

Work completed:
- Re-audited the repository, reference document locations, current Git state, code, tests, data, docs, and diagrams after context loss.
- Confirmed the previous Codex Security scan report exists at `C:\tmp\codex-security-scans\Applied10_Group05\6ff6867_20260504T124638\report.md`.
- Reviewed the discovery, validation, attack-path, coverage-ledger, and fix artifacts.
- Found no additional code-level security issue in this resumed pass.
- Added the missing local security hardening review section to `docs/CODEX_REVIEW.md`.

Tests:
- `python -m unittest discover -s tests` -> 63 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed with only normal Windows LF-to-CRLF warnings.

Requirement decisions made:
- The earlier `FIT5057` reference path does not contain the requested Assignment 3 folder; the current authoritative files are under `D:\Documents\Collection\FIT5136\Assignment\Assignment 3 (40%)`.
- `FIT5136_S1_2026_Applied10_Group05_A2.pdf` was found under `D:\Documents\Collection\FIT5136\Assignment\Assignment 2 (15%)`.
- `FIT5136_Class_Diagram.plantuml` was not found under `D:\Documents\Collection`.

Known issues:
- The current security hardening remains uncommitted by user request.
- PlantUML source is aligned but not rendered locally.
- Reference PDFs were not copied into `docs/reference/`.

Next exact task:
- User reviews the current dirty working tree and commits the coherent security slice if accepted.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-05-04 Local Security Hardening Slice

Current branch: `main`

Latest commit before this slice: `6ff6867`

Files changed:
- `src/mssrb/util/security.py`
- `src/mssrb/service/auth_service.py`
- `src/mssrb/boundary/menu_renderer.py`
- `src/mssrb/boundary/terminal_app.py`
- `src/mssrb/service/funds_service.py`
- `src/mssrb/util/csv_utils.py`
- `src/mssrb/repository/account_repository.py`
- `src/mssrb/repository/room_repository.py`
- `src/mssrb/repository/deposit_repository.py`
- `src/mssrb/repository/strike_repository.py`
- `src/mssrb/repository/transaction_repository.py`
- `tests/test_auth.py`
- `tests/test_funds_package_promo.py`
- `data/accounts.csv`
- `README.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/TRACEABILITY_MATRIX.md`
- `diagrams/detailed_class_diagram.plantuml`
- `docs/AGENT_HANDOFF.md`

Security fixes completed:
- Demo data reset now requires admin credential confirmation before CSV state is rewritten.
- Password prompts now use hidden terminal input via Python standard-library `getpass`.
- Password storage now uses salted PBKDF2-SHA256 via Python standard-library `hashlib.pbkdf2_hmac`; legacy SHA-256 hashes migrate after successful login.
- Internal `FundsService.debit()` and `credit()` now reject negative values so sign inversion cannot credit/debit balances accidentally.
- Formula-leading free text is neutralised before writing to CSV evidence files.
- Tracked demo account hashes in `data/accounts.csv` were upgraded to PBKDF2 format.

Requirement fit:
- No external libraries, APIs, databases, payment gateways, or non-CSV persistence were added.
- The app remains Python 3.13 terminal-only and uses Python standard-library modules only.
- Password change/reset remains unsupported.
- Admin self-registration and account management remain unsupported.

Security scan artifacts:
- `C:\tmp\codex-security-scans\Applied10_Group05\6ff6867_20260504T124638\report.md` will be the final scan report path.
- Phase artifacts are under `C:\tmp\codex-security-scans\Applied10_Group05\6ff6867_20260504T124638\artifacts`.

Verification:
- `python -m unittest discover -s tests -p "test_auth.py"` -> 20 tests passed.
- `python -m unittest discover -s tests -p "test_funds_package_promo.py"` -> 9 tests passed.
- `python -m unittest discover -s tests` -> 63 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- `git diff --check` -> passed; Git printed normal Windows LF-to-CRLF warnings.
- Import audit over `main.py`, `src`, and `tests` found only Python standard-library imports and project-local `mssrb` imports.

User constraint:
- No commit or push was performed.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-05-04 Phone Error Message Fix

Current branch: `main`

Latest commit before this slice: `16401cc`

Files changed:
- `src/mssrb/validator/account_validator.py`
- `tests/test_auth.py`
- `docs/AGENT_HANDOFF.md`

Feature completed:
- Phone validation now gives a specific message for 9-digit mobile-looking numbers such as `452580124`: Australian mobile numbers must start with `04`.
- The underlying accepted formats are unchanged: domestic `04XXXXXXXX` mobile, domestic `0[2378]XXXXXXXX` landline, and `+61` notation normalised to domestic form.

Tests:
- `python -m unittest discover -s tests` -> 57 tests passed.
- `python -m compileall -q main.py src tests` -> passed.
- Terminal smoke for registration phone `452580124` showed the new leading-zero message.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-05-04 Booking Date and Opening-Hours Scope Fix

Current branch: `main`

Latest commit before this slice: `5ec1a14`

Files changed:
- `src/mssrb/boundary/admin_menu.py`
- `src/mssrb/boundary/student_menu.py`
- `src/mssrb/validator/room_validator.py`
- `tests/test_room_booking.py`
- `diagrams/detailed_class_diagram.plantuml`
- `README.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/CODEX_REVIEW.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/AGENT_HANDOFF.md`

Feature completed:
- Booking dates before today or more than 21 days ahead are rejected immediately after date input.
- Admin opening-hours prompts and validation now clearly state that only same-day opening intervals are supported.
- Overnight or 24-hour opening schedules remain out of scope unless the tutor/client confirms cross-date room hours.

Tests:
- `python -m unittest discover -s tests` -> 56 tests passed.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-05-04 Opening-Hours Display Fix

Current branch: `main`

Latest commit before this slice: `d905458`

Files changed:
- `src/mssrb/boundary/admin_menu.py`
- `src/mssrb/boundary/student_menu.py`
- `src/mssrb/boundary/terminal_app.py`
- `src/mssrb/boundary/menu_renderer.py`
- `tests/test_room_booking.py`
- `diagrams/detailed_class_diagram.plantuml`
- `README.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/CODEX_REVIEW.md`
- `docs/AGENT_HANDOFF.md`

Feature completed:
- Admin room selection lists now show readable opening hours.
- Admin opening-hours update flow shows current opening hours before entering replacement times.
- Student room browsing, room details, booking request, and checkout review now show opening hours.
- Public room browsing/details now show opening hours instead of only the number of opening-hour rows.

Tests:
- `python -m unittest discover -s tests` -> 55 tests passed.
- `python -m compileall -q main.py src tests` -> passed.

Known issues:
- PlantUML rendering still depends on local PlantUML tooling.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-05-03 Class Diagram Final Check Slice

Current branch: `main`

Latest commit before this slice: `1448f90`

Files changed:
- `src/mssrb/controller/admin_controller.py`
- `src/mssrb/service/admin_service.py`
- `diagrams/detailed_class_diagram.plantuml`
- `docs/DIAGRAM_CODE_ALIGNMENT_AUDIT.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/CODEX_REVIEW.md`
- `docs/AGENT_HANDOFF.md`

Alignment status:
- The detailed class diagram was rechecked against the current code and the
  latest assessment-rubric critique.
- Class stereotypes now use only `<<Boundary>>`, `<<Controller>>`, and
  `<<Entity>>`; package names still identify implementation layers such as
  services, repositories, validators, and utilities.
- Enum stereotypes were removed.
- `CheckoutQuote` is marked `<<Entity>>` to satisfy the course's three
  stereotype rule, with a note that it remains a transient checkout review DTO.
- Formal admin operation signatures replaced risky `*args`/`**kwargs`
  forwarding signatures in the diagram and now in the matching
  `AdminController`/`AdminService` wrappers.
- `register_with_role()` was removed from the final diagram so it is not
  mistaken for supported admin self-registration or generic role registration.
- Room type pricing, equipment bundle scope, then-current no-show conduct handling,
  package-hour usage, strike-ban constraints, and optional transaction
  references are now documented directly in the class diagram.
- Repository composition links now show the actual `CsvRepository`
  multiplicities: one CSV helper for normal repositories and two for
  `RoomRepository`/`StrikeRepository`.
- Mechanical class/method/attribute mapping check found no missing classes or
  methods. It found one attribute-name drift, corrected from
  `FixedClock.fixed_now` to `_fixed_now`.
- Python code was only micro-tuned for admin wrapper signatures; behaviour is
  unchanged.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 54 tests passed.
- Final verification: `python -m unittest discover -s tests` -> 54 tests passed.
- `git diff --check` returned no whitespace errors; Git printed normal Windows
  LF-to-CRLF warnings.

Remaining mismatches and risks:
- PlantUML rendering was not performed because the local `plantuml` command was
  not available.
- Services/repositories/validators are shown as `<<Controller>>` to match the
  course's three-stereotype requirement, even though the package names retain
  their implementation-layer roles.
- Enums are left without stereotypes because they are enum blocks. `CheckoutQuote`
  is stereotyped for the rubric and clarified by note.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-05-03 Full Diagram Resync

Current branch: `main`

Latest commit before this slice: `80deac1`

Files changed:
- `diagrams/detailed_class_diagram.plantuml`
- `diagrams/detailed_sequence_diagram.plantuml`
- `docs/DIAGRAM_CODE_ALIGNMENT_AUDIT.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/CODEX_REVIEW.md`
- `docs/AGENT_HANDOFF.md`

Alignment status:
- All current diagram files under `diagrams/` were rechecked against the code.
- The detailed class diagram now includes current terminal helper methods for registration, room filtering, student booking request/review, cancellation preview display, admin numbered selection, admin review screens, and admin parser helpers.
- The detailed sequence diagram still uses the primary student room-search and checkout-confirmation scenario, now aligned with current local input validation, modify/cancel/confirm checkout review branches, and retry/back error handling.
- No Python code was changed.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 54 tests passed.
- Sequence fragment balance check: no unclosed `alt`/`opt`/`loop` fragments.
- After diagram/docs resync: `python -m unittest discover -s tests` -> 54 tests passed.
- `git diff --check` returned no whitespace errors; Git printed normal Windows LF-to-CRLF warnings.

Remaining mismatches and risks:
- PlantUML rendering was not performed in this environment; render both diagrams before submission if PlantUML tooling is available.
- Cancellation preview is documented in the class diagram and traceability matrix. The sequence diagram remains focused on the main booking checkout flow to keep it readable.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-05-02 Large-Room Rule Confirmation Slice

Current branch: `main`

Latest commit before this slice: `3e56ef7`

Files changed:
- `src/mssrb/util/constants.py`
- `tests/test_room_booking.py`
- `tests/test_cancellation_admin.py`
- `docs/REQUIREMENTS_BASELINE.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/CODEX_REVIEW.md`
- `docs/AGENT_HANDOFF.md`
- `docs/AI_ACKNOWLEDGEMENT.md`
- `README.md`

Fix completed:
- Replaced the earlier large-room late-cancellation threshold assumption with the confirmed rule: late cancellation is less than 4 hours before the booking start time.
- Kept large-room 24-hour advance booking, 2-hour minimum booking duration, and no-show full-payment forfeiture in place.
- Added tests for large-room minimum duration, on-time large-room cancellation more than 4 hours before start, late large-room cancellation within 4 hours with 30% refund, and large-room no-show full forfeiture.
- Updated documentation so the previous late-cancellation assumption is no longer presented as the current rule.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 51 tests passed.
- After large-room rule update: `python -m unittest discover -s tests` -> 54 tests passed.

Known issues:
- No CSV seed data changed in this slice.
- No diagram source change was required because class/sequence structure did not change.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-04-29 Registration Field-Level Validation Slice

Current branch: `main`

Latest commit before this slice: `5d3307c`

Files changed:
- `src/mssrb/validator/account_validator.py`
- `src/mssrb/service/auth_service.py`
- `src/mssrb/boundary/terminal_app.py`
- `src/mssrb/service/seed_service.py`
- `tests/test_auth.py`
- `data/accounts.csv`
- `diagrams/detailed_class_diagram.plantuml`
- `docs/REQUIREMENTS_BASELINE.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/CODEX_REVIEW.md`
- `docs/DIAGRAM_CODE_ALIGNMENT_AUDIT.md`
- `docs/AGENT_HANDOFF.md`
- `README.md`

Fix completed:
- Added central 8-digit numeric student ID validation and normalisation.
- Changed public registration prompts so student ID, student email, and password give immediate field-level errors instead of waiting until after phone entry.
- Added field-level uniqueness checks for student ID and email in the registration boundary.
- Updated seeded/demo student IDs to 8-digit numeric values.

Requirement decision:
- The current source set confirms student ID uniqueness but not an official Monash student ID format. MSSRB now treats 8-digit numeric IDs, such as `30874157`, as the prototype input rule so invalid text input can be rejected immediately.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 49 tests passed.
- After registration validation update: `python -m unittest discover -s tests` -> 51 tests passed.

Known issues:
- No password reset/change workflow was added; it remains outside confirmed scope.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-04-29 Create-Room Guidance Polish Slice

Current branch: `main`

Latest commit before this slice: `c12b931`

Files changed:
- `src/mssrb/boundary/admin_menu.py`
- `tests/test_cancellation_admin.py`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/CODEX_REVIEW.md`
- `docs/AGENT_HANDOFF.md`

Fix completed:
- Replaced the vague `Type and capacity` example with a room-type rule summary showing the allowed capacity range and fixed hourly price for small, medium, and large rooms.
- Reworded the optional characteristics prompt to start with `(Optional)` so admins can see that the field may be left blank.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 49 tests passed.
- After create-room guidance polish: `python -m unittest discover -s tests` -> 49 tests passed.

Known issues:
- No business rule, CSV schema, or seed-data change was made in this slice.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-04-29 Admin UX Polish and Checkout Demo Seed Slice

Current branch: `main`

Latest commit before this slice: `4ec4a84`

Files changed:
- `src/mssrb/boundary/admin_menu.py`
- `src/mssrb/service/seed_service.py`
- `tests/test_cancellation_admin.py`
- `tests/test_funds_package_promo.py`
- `data/accounts.csv`
- `data/bookings.csv`
- `data/transactions.csv`
- `diagrams/detailed_class_diagram.plantuml`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/CODEX_REVIEW.md`
- `docs/AGENT_HANDOFF.md`
- `README.md`

Fix completed:
- Added a create-room example guide before admin room fields so admins can see the expected room name, building, location, type/capacity, characteristics, opening-hours, price, and equipment responsibilities.
- Reworded delete-room review as an explicit warning and safety check before the final confirmation prompt.
- Added a seeded checked-in booking for admin option 8; the current HD demo seed uses `BOOKING-DEMO-CHECKOUT`.
- Updated student 1 demo balance and transaction history in that earlier slice; the current HD demo seed sets student 1 to AUD 800.00 with package-history evidence.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 47 tests passed.
- After admin UX polish: `python -m unittest discover -s tests` -> 49 tests passed.

Known issues:
- Check-in timing rules were not changed in this slice. Check-in remains service-limited to after booking start and before the final 15 minutes.
- PlantUML source was updated for the new admin helper methods, but diagrams were not rendered locally.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-04-29 Admin Terminal UX Repair Slice

Current branch: `main`

Latest commit before this slice: `792d7ac`

Files changed:
- `src/mssrb/boundary/admin_menu.py`
- `src/mssrb/boundary/student_menu.py`
- `tests/test_cancellation_admin.py`
- `tests/test_funds_package_promo.py`
- `diagrams/detailed_class_diagram.plantuml`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/CODEX_REVIEW.md`
- `docs/DIAGRAM_CODE_ALIGNMENT_AUDIT.md`
- `docs/AGENT_HANDOFF.md`
- `README.md`

Fix completed:
- Reworked admin room actions to show numbered room choices for standard-equipment updates, opening-hours updates, and deletion.
- Reworked admin booking actions to show numbered booking choices sorted from nearest to farthest from the current clock.
- Added review/confirmation screens before admin room deletion, equipment updates, opening-hours updates, check-in, check-out, and no-show marking.
- Added local retry/back handling for admin create-room fields, opening hours, room selection, booking selection, equipment damage input, and service validation errors.
- Clarified the create-room characteristics prompt with examples of study-space notes.
- Hid internal package purchase IDs from student history by displaying readable small-room package labels.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 43 tests passed.
- After admin UX repair: `python -m unittest discover -s tests` -> 47 tests passed.

Known issues:
- PlantUML source was updated for the new boundary helper methods, but diagrams were not rendered locally.
- Core admin business rules are unchanged; no non-mutating no-show preview helper was added.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-04-29 Terminal UX Repair Slice

Current branch: `main`

Latest commit before this slice: `796ea12`

Files changed:
- `src/mssrb/boundary/menu_renderer.py`
- `src/mssrb/boundary/student_menu.py`
- `src/mssrb/boundary/terminal_app.py`
- `src/mssrb/validator/account_validator.py`
- `src/mssrb/service/auth_service.py`
- `src/mssrb/service/cancellation_service.py`
- `src/mssrb/controller/booking_controller.py`
- `tests/test_auth.py`
- `tests/test_room_booking.py`
- `tests/test_cancellation_admin.py`
- `diagrams/detailed_class_diagram.plantuml`
- `diagrams/detailed_sequence_diagram.plantuml`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/CODEX_REVIEW.md`
- `docs/AGENT_HANDOFF.md`

Fix completed:
- Moved phone editing under the profile screen and added phone-update confirmation.
- Added Australian phone validation and normalisation for registration and phone updates.
- Added reusable terminal retry/back helpers supporting `0`, `B`, and `back`.
- Reworked student room browsing and booking to use numbered room results, room details, filters, and local retry/back instead of raw room ID entry.
- Added `YYYY-MM-DD` and `DD/MM/YYYY` date input support.
- Added cancellation preview and explicit confirmation before any cancellation mutation.
- Added confirmation before small-room package purchase.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 37 tests passed.
- After UX repair: `python -m unittest discover -s tests` -> 43 tests passed.

Known issues:
- Admin menu still uses a simpler terminal style than the repaired student flow. Core admin rules remain covered by service/controller tests.
- PlantUML diagrams were updated as source text but not rendered locally.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-04-29 Diagram-Code Alignment Pass

Current branch: `main`

Latest commit before this slice: `c234cd4`

Files changed:
- `diagrams/detailed_class_diagram.plantuml`
- `diagrams/detailed_sequence_diagram.plantuml`
- `docs/DIAGRAM_CODE_ALIGNMENT_AUDIT.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/CODEX_REVIEW.md`
- `docs/AGENT_HANDOFF.md`

Alignment status:
- Detailed class diagram now maps to the current code layers, stereotypes, class names, major attributes, public use-case methods, validators, repositories, services, utility time classes, and CSV-ID domain relationships.
- Detailed sequence diagram now maps to the implemented student room search, side-effect-free checkout preparation, final availability recheck, package-hour use, internal funds debits, transaction records, equipment deposit persistence, promo redemption, and booking confirmation flow.
- No Python code was changed.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 37 tests passed.
- Sequence fragment balance check: no unclosed `alt`/`opt`/`loop` fragments.
- After diagram/docs alignment: `python -m unittest discover -s tests` -> 37 tests passed.
- `git diff --check` returned no whitespace errors; Git printed normal Windows LF-to-CRLF warnings.

Remaining mismatches and risks:
- PlantUML rendering was not performed because no local `plantuml` command or jar was available.
- Later requirement work confirms the large-room late-cancellation threshold as 4 hours before start time.

Next recommended task:
- Render both PlantUML diagrams in an environment with PlantUML installed and visually inspect layout/readability before submission.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-04-29 Code Commenting and Docstring Pass

Current branch: `main`

Latest commit before this slice: `376fca7`

Files changed:
- Added module, class, method/function docstrings across `main.py`, `src/mssrb/`, and focused unit tests.
- Added business-rule comments for booking checkout, final availability recheck, CSV persistence, package-hour limits, fixed room prices, equipment deposits, cancellations, no-show handling, strikes, bans, unsupported auth/admin actions, and clock-controlled tests.
- Added `docs/CODE_COMMENTING_STANDARD.md`.
- Updated `docs/CODEX_REVIEW.md` with this documentation-only review summary.

Behaviour:
- No business logic, menu flow, CSV schema, seed data, or validation rule changes were made.

Verification:
- Baseline before edits: `python -m unittest discover -s tests` -> 37 tests passed.
- After docstring/comment edits: `python -m unittest discover -s tests` -> 37 tests passed.
- `git diff --check` returned no whitespace errors; Git printed normal Windows LF-to-CRLF warnings.

Known issues:
- No manual terminal walkthrough was performed for this documentation-only slice because automated tests covered unchanged behaviour.
- PlantUML rendering remains outside this slice.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-04-29 Slice 1-6 Implementation Pass

Current branch: `main`

Latest implementation commit hash: `7c7bb82`

Files changed:
- Added `main.py`.
- Replaced broken `src/ application.py` with `src/mssrb/` package.
- Added CSV data files under `data/` by running the app.
- Added unit tests under `tests/`.
- Added required documentation under `docs/`.
- Added PlantUML diagrams under `diagrams/`.
- Added `AGENTS.md` and completed `README.md`.

Features completed:
- Student registration and login.
- Default admin login.
- Seed accounts with `Student123!` and `Admin1234!`.
- Password policy without undocumented special-character requirement.
- Phone-only profile edit.
- Internal top-up and transaction history.
- Package purchase and small-room package usage.
- `NEWBIE20` first eligible small-room booking discount.
- Room catalogue, fixed pricing, opening hours, calculated availability.
- Booking checkout review and final confirmation.
- Conflict, overlap, duplicate, booking-window, duration, advance-rule, booking-limit, and ban checks.
- Additional equipment deposit hold/refund/damage handling.
- Cancellation refunds, late strikes, and 3-month ban.
- Admin room creation, equipment update, opening-hours update, deletion block, check-in, and check-out.

Tests added:
- `tests/test_auth.py`
- `tests/test_funds_package_promo.py`
- `tests/test_room_booking.py`
- `tests/test_cancellation_admin.py`

Latest test result:
- `python -m unittest discover -s tests`
- 29 tests passed.

Requirement decisions made:
- Seed passwords are team-defined because the client notes do not specify passwords.
- Validator does not require `!`; seed passwords include `!`.
- Later requirement work confirms large-room late cancellation as less than 4 hours before start time with a 30% refund.
- Reference files are kept at the external FIT5136 path rather than copied into Git.

Known issues:
- Terminal UX is simple but usable.
- PlantUML diagrams have not been rendered in this environment.

Next exact task:
- Review terminal demonstration flow manually using the marker scenarios in `docs/BLACK_BOX_TEST_PLAN.md`.
- Render PlantUML diagrams if PlantUML tooling is available.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-04-29 Pre-Push Requirement Fix Slice

Current branch: `main`

Latest commit before this slice: `6e8072d`

Files changed:
- `src/mssrb/service/admin_service.py`
- `src/mssrb/service/room_service.py`
- `src/mssrb/controller/admin_controller.py`
- `src/mssrb/boundary/admin_menu.py`
- `src/mssrb/boundary/student_menu.py`
- `src/mssrb/boundary/terminal_app.py`
- `src/mssrb/boundary/menu_renderer.py`
- `src/mssrb/service/seed_service.py`
- `src/mssrb/util/constants.py`
- `src/mssrb/util/clock.py`
- `src/mssrb/entity/enums.py`
- `src/mssrb/app.py`
- `tests/test_cancellation_admin.py`
- `tests/test_funds_package_promo.py`
- `tests/test_room_booking.py`
- `data/*.csv`
- `README.md`
- `docs/REQUIREMENTS_BASELINE.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/CODEX_REVIEW.md`
- `diagrams/detailed_class_diagram.plantuml`

Feature completed:
- Implemented admin no-show recording with 27 April room-type forfeiture rules.
- Added check-in timing guard: check-in is allowed after start and before the final 15 minutes; final-15-minute or later handling is no-show.
- Fixed room deletion/opening-hours blocking to use active/future booking logic instead of all old confirmed bookings.
- Replaced raw room filter parsing errors with clear validation messages.
- Corrected demo seed data so package purchase and package-hour usage are visible in CSV history.

Tests:
- `python -m unittest discover -s tests`
- 37 tests passed.

Requirement decisions:
- 27 April tutor/client update is treated as authoritative over team-written notes where conflicts appear.
- This historical slice used the then-current no-show conduct baseline; the 2026-05-13 business-flow slice supersedes it so no-show now records conduct strikes.
- Small-room no-show restores/refunds 20% and forfeits 80%; medium/large no-show has no room refund.
- Additional-equipment deposit is refunded on no-show because equipment was not issued through check-in.

Known issues:
- PlantUML rendering command is still not available locally.
- Later requirement work confirms the large-room late-cancellation threshold as 4 hours before start time.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-04-29 Pre-Push Audit Patch

Current branch: `main`

Latest patch commit hash: `820633e`

Files changed:
- `diagrams/detailed_sequence_diagram.plantuml`
- `docs/CODEX_REVIEW.md`
- `docs/AGENT_HANDOFF.md`

Fix completed:
- Replaced PlantUML `database` sequence symbols for repositories with CSV repository lifelines so the diagram does not imply a forbidden database.

Verification:
- `python -m unittest discover -s tests` was already passing before this diagram-only patch; rerun before push.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-04-29 Search UI and Diagram/Test Fix Slice

Current branch: `main`

Latest fix commit hash: `a46c122`

Files changed:
- `src/mssrb/boundary/student_menu.py`
- `src/mssrb/boundary/terminal_app.py`
- `tests/test_cancellation_admin.py`
- `tests/test_funds_package_promo.py`
- `diagrams/detailed_class_diagram.plantuml`
- `diagrams/detailed_sequence_diagram.plantuml`
- `docs/AI_ACKNOWLEDGEMENT.md`
- `docs/TRACEABILITY_MATRIX.md`
- `docs/BLACK_BOX_TEST_PLAN.md`
- `docs/CODEX_REVIEW.md`
- `README.md`

Fixes completed:
- Exposed room search/filter UI from both logged-in student menu and public browse menu.
- Added capacity/type/building/location/date/time filtering path to terminal browse flow.
- Corrected class diagram repository stereotypes to `<<Entity>>`.
- Moved `AppContext` into the controller/wiring area of the class diagram.
- Added a sequence-diagram loop fragment for checking existing bookings.
- Expanded AI acknowledgement while clarifying it is an acknowledgement record only.
- Added tests for on-time cancellation full refund/no strike and `NEWBIE20` rejection on non-small rooms.

Verification:
- `python -m unittest discover -s tests` -> 31 tests passed.
- Smoke tested public room browse with `MEDIUM` and capacity `5`; only the medium room was shown and the app exited cleanly.

Known issues:
- PlantUML rendering command is still not available locally.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-04-29 PlantUML Syntax Fix

Current branch: `main`

Latest syntax fix commit hash: `4e26a29`

Files changed:
- `diagrams/detailed_class_diagram.plantuml`
- `docs/AGENT_HANDOFF.md`

Fix completed:
- Replaced the standalone top-level `note top` block with `legend ... endlegend` because PlantUML 1.2026.3beta8 inferred an activity diagram and failed at `package "Boundary"`.

Tests:
- `python -m unittest discover -s tests`
- 29 tests passed.

Next exact command:
```powershell
python -m unittest discover -s tests
```

## 2026-04-29 Detailed Class Diagram Alignment

Current branch: `main`

Latest diagram implementation commit hash: `f86038e`

Files changed:
- `diagrams/detailed_class_diagram.plantuml`
- `docs/AGENT_HANDOFF.md`
- `docs/CODEX_REVIEW.md`

Feature completed:
- Updated detailed class diagram from the initial diagram toward the latest requirement baseline.
- Preserved initial class names where safe: `Account`, `Student`, `Admin`, `Room`, `OpeningHours`, `TimeSlot`, `Booking`, `EquipmentBundle`, `Transaction`, `Strike`, `BookingBan`, `PromoCodeRedemption`, `Package`, `EquipmentDeposit`, and `AccountRole`.
- Kept implementation alignment using PlantUML aliases where Python code uses different internal names, such as `PackagePurchase` and `Deposit`.
- Documented why `Building`, `StudentWallet`, and `AvailabilityStatus` are not retained as separate implementation classes.

Tests:
- `python -m unittest discover -s tests`
- 29 tests passed.

Known issues:
- PlantUML command/jar is not available locally, so the diagram was not rendered to an image in this environment.

Next exact command:
```powershell
python -m unittest discover -s tests
```
