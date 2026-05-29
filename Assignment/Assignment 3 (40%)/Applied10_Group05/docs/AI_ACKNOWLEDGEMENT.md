# AI Acknowledgement

Project: Monash Smart Study Room Booking System (MSSRB)
Unit: FIT5136 Assessment 3 Part A
Team: Applied10 Group05
Document purpose: transparent acknowledgement of AI assistance used during the
software development, review, testing, and documentation process.

This acknowledgement is not a requirements source and does not override the
Software Requirements Specification, tutor/client clarifications, marking
rubrics, or the repository requirement baseline. The submitted work remains the
responsibility of the student team.

## Declaration

The team used AI tools as supervised development assistants. AI was used to help
read, compare, draft, refactor, review, and verify project artefacts, but not as
an independent authority for requirements, marks, or final correctness.

All accepted project behaviour was checked against the repository requirement
baseline and the available official/source documents. Where AI suggestions
conflicted with confirmed requirements, the confirmed requirements were treated
as authoritative and the AI output was rejected or revised.

## AI Tools Used

| Tool | Provider | Main role in this project |
| --- | --- | --- |
| Codex | OpenAI | Repository-aware coding assistant for implementation slices, conflict resolution, documentation drafting, regression review, and handoff records. |
| ChatGPT / OpenAI models | OpenAI | Requirements explanation, wording refinement, review checklists, and documentation support. |
| Claude / Claude Code, where used by the team | Anthropic | Pair-programming and review support during earlier project work, including requirement interpretation, code drafting, and documentation assistance. |

The team may have used more than one AI interface over the project lifetime, but
the final repository artefacts were reviewed in the local Git repository before
being accepted.

## How AI Assistance Was Used

### Requirements and Scope Control

AI helped compare the project implementation against:

- the MSSRB Software Requirements Specification;
- client/tutor requirement updates;
- Assessment 3 Part A and Part B instructions;
- sprint and final handover rubrics;
- the repository decision log in `docs/REQUIREMENTS_BASELINE.md`.

AI assistance was used to identify conflicts such as unsupported roles, admin
price editing, manual availability status, equipment stock management, password
reset/change, external payments, database use, and old A1/A2 design drift.
Those features were either kept out of the application or documented as
unsupported.

### Architecture and Implementation Support

AI helped draft and review Python code within the existing object-oriented
architecture:

- `boundary` for terminal menus and rendering;
- `controller` for use-case orchestration;
- `service` for business rules;
- `repository` for CSV persistence;
- `entity` for domain dataclasses and enums;
- `validator` for validation;
- `util` for constants, clock, money, security, CSV safety, and exceptions.

AI suggestions were accepted only when they preserved the confirmed constraints:
Python 3.13 terminal application, Python standard library only, CSV/text
persistence, no database, no external APIs, and exactly the supported `Student`
and `Admin` roles.

### Testing and Verification Support

AI helped propose and review deterministic `unittest` coverage for:

- authentication, registration, password policy, and hidden password prompts;
- Australian phone validation and phone-only profile editing;
- room pricing, room capacity, opening hours, and calculated availability;
- booking date window, duration, minimum duration, and advance-notice rules;
- checkout review, no pre-confirmation mutation, and final availability recheck;
- internal balance, top-up limits, package hours, promo rules, and deposits;
- cancellation preview, refunds, forfeits, strikes, and bans;
- admin room management, check-in, check-out, no-show, and confirm-show flows;
- CSV formula-leading text neutralisation and repository safety.

The accepted automated regression gate remains:

```powershell
python -m unittest discover -s tests
```

AI-generated test ideas were not treated as evidence by themselves. They were
converted into project tests only when they mapped to a real requirement or a
real implementation risk.

### Documentation and Handover Support

AI helped draft, organise, and review project documentation, including:

- `README.md`;
- `docs/REQUIREMENTS_BASELINE.md`;
- `docs/TRACEABILITY_MATRIX.md`;
- `docs/BLACK_BOX_TEST_PLAN.md`;
- `docs/DEMO_FLOW_GUIDE.md`;
- `docs/HANDOFF.md`;
- `docs/REVIEW.md`;
- this acknowledgement file.

AI was also used to identify documentation drift, such as files referenced by
traceability or README text that were missing from the current working tree.
Those issues remain the responsibility of the team to resolve before final
submission.

### Diagram and Design Review Support

AI assisted with class-diagram and sequence-diagram analysis during the project,
including checking whether diagram content matched the implemented boundary,
controller, service, repository, validator, entity, and utility classes.

At the time this acknowledgement was restored, the working tree did not contain
the expected `diagrams/` directory. Any final diagram deliverable must therefore
be checked separately against the current implementation before submission.

## Human Review and Accountability

The student team remains responsible for:

- deciding which AI suggestions to accept or reject;
- validating all requirements against authoritative sources;
- reviewing every committed code and documentation change;
- ensuring GitLab history and handover evidence are accurate;
- running the required tests before submission;
- demonstrating the system honestly during marking;
- correcting any generated text that is incomplete, misleading, or inconsistent
  with the implemented system.

No AI output should be interpreted as a substitute for team understanding of the
codebase, UML/design artefacts, testing evidence, or final demonstration.

## Academic Integrity Boundaries

AI was not used to bypass academic-integrity requirements. Specifically:

- AI was not treated as a source of truth for client requirements.
- AI was not used to fabricate test results, Git history, sprint evidence,
  meeting records, or client/tutor feedback.
- AI was not used to add unsupported external libraries, external APIs,
  payment services, or databases.
- AI was not used to hide generated assistance from this acknowledgement.
- AI-generated explanations were reviewed and edited before being retained in
  repository documentation.

Where AI materially assisted a deliverable, this file records that assistance at
project level. The team should still follow any additional Monash or FIT5136
submission instructions about AI declaration forms, Moodle comments, or GitLab
evidence.

## Data and Privacy Handling

AI assistance was applied to project code, project documentation, synthetic demo
data, and assessment reference material supplied for the assignment. The system
does not require real payment details, real banking details, external API
credentials, or private production data.

Demo accounts and passwords documented in the repository are intentionally
assessment/demo credentials. Stored account data uses salted PBKDF2-SHA256
hashes in CSV, and legacy hash migration is tested.

## Verification Evidence

The repository records verification evidence in:

- `docs/HANDOFF.md` for dated work slices, changed files, and commands run;
- `docs/REVIEW.md` for internal readiness findings and remaining risks;
- `docs/TRACEABILITY_MATRIX.md` for requirement-to-code/test/document mapping;
- `docs/BLACK_BOX_TEST_PLAN.md` for manual scenario coverage;
- `tests/` for deterministic `unittest` regression coverage.

Before final submission, the team should ensure that the latest handoff/review
entries, README, diagrams, traceability matrix, black-box plan, and this file all
match the actual submitted repository state.

## Final Responsibility Statement

AI assistance improved speed, coverage, and review depth, but the project is not
submitted on the authority of AI. The Applied10 Group05 team accepts
responsibility for the final code, tests, documentation, diagrams, CSV data,
GitLab evidence, and live demonstration.
