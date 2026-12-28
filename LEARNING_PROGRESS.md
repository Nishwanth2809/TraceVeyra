# Learning progress

## Current position

Resume point: T01, Day 1 assessment at code commit d99679f. Read [assessment and exercise A01](docs/learning/DAY_01_ASSESSMENT.md), [learning roadmap](LEARNING_ROADMAP.md) and [development progress](DEVELOPMENT_PROGRESS.md).

No independent answers, exercise submission, reviewed revision or mastery score have been recorded. Do not infer knowledge gaps as demonstrated errors: the topics below are unassessed areas to check. Existing assistant-generated code and passing tests are software evidence, not learner evaluation.

## Task evidence register

| Task | Learning state | Evidence and next gate |
|---|---|---|
| T01 | Concepts introduced; A01 assigned; submission pending | Architecture and telemetry lesson available. First submit architecture/time/missingness answers, then A01 code or pseudocode and tests. No score assigned. |
| T02 | Telemetry/time concepts introduced; transport/environment mastery unassessed | Existing dataclass lesson is available; independent strict-schema exercise and review remain pending after T01. |
| T03 | Ingestion defects explained; independent exercise/review pending | Existing draft loses fields, mismatches IDs and breaks mixed replay/export. No repair integrated under the new learning gate. |
| T04 | Unassessed | Follow the matched roadmap objectives, independent exercise and evaluation; do not assume mastery from prerequisites or generated artifacts. |
| T05 | Unassessed | Follow the matched roadmap objectives, independent exercise and evaluation; do not assume mastery from prerequisites or generated artifacts. |
| T06 | Unassessed | Follow the matched roadmap objectives, independent exercise and evaluation; do not assume mastery from prerequisites or generated artifacts. |
| T07 | Unassessed | Follow the matched roadmap objectives, independent exercise and evaluation; do not assume mastery from prerequisites or generated artifacts. |
| T08 | Unassessed | Follow the matched roadmap objectives, independent exercise and evaluation; do not assume mastery from prerequisites or generated artifacts. |
| T09 | Unassessed | Follow the matched roadmap objectives, independent exercise and evaluation; do not assume mastery from prerequisites or generated artifacts. |
| T10 | Unassessed | Follow the matched roadmap objectives, independent exercise and evaluation; do not assume mastery from prerequisites or generated artifacts. |
| T11 | Unassessed | Follow the matched roadmap objectives, independent exercise and evaluation; do not assume mastery from prerequisites or generated artifacts. |
| T12 | Unassessed | Follow the matched roadmap objectives, independent exercise and evaluation; do not assume mastery from prerequisites or generated artifacts. |
| T13 | Unassessed | Follow the matched roadmap objectives, independent exercise and evaluation; do not assume mastery from prerequisites or generated artifacts. |
| T14 | Unassessed | Follow the matched roadmap objectives, independent exercise and evaluation; do not assume mastery from prerequisites or generated artifacts. |
| T15 | Unassessed | Follow the matched roadmap objectives, independent exercise and evaluation; do not assume mastery from prerequisites or generated artifacts. |
| T16 | Unassessed | Follow the matched roadmap objectives, independent exercise and evaluation; do not assume mastery from prerequisites or generated artifacts. |
| T17 | Unassessed | Follow the matched roadmap objectives, independent exercise and evaluation; do not assume mastery from prerequisites or generated artifacts. |
| T18 | Unassessed | Follow the matched roadmap objectives, independent exercise and evaluation; do not assume mastery from prerequisites or generated artifacts. |
| T19 | Unassessed | Follow the matched roadmap objectives, independent exercise and evaluation; do not assume mastery from prerequisites or generated artifacts. |
| T20 | Unassessed | Follow the matched roadmap objectives, independent exercise and evaluation; do not assume mastery from prerequisites or generated artifacts. |

## This resumption session

Reviewed the live instructions, roadmaps, progress, source, Git status/log and pending learner submissions. No new commits or application-code differences were found since the ingestion review. Earlier uncommitted documentation changes were preserved. LEARNING_PROGRESS.md was absent and is now established.

Today's teaching focus is the producer/consumer data contract: browser JSON → FastAPI → Node simulator or ingest handler → SQLite → engine/replay → browser. The inspected receipt example returned 50 with a total field and raised a caught KeyError when that required field was missing. It is illustrative Python, not production code or research evidence.

Baseline check actually executed: python -m unittest -v, 32 tests passed in 4.355 seconds. No application feature or exercise solution was implemented. Ingestion mixed-path regressions were not rerun in this session because the code is unchanged and their previous isolated reproduction is already documented. Baseline success does not close those defects. Guided integration, submission code review and learner-test debugging await the user's attempt; do not mark those steps complete.

## Unassessed topics and targeted checks

| Topic | Current evidence | What will establish understanding |
|---|---|---|
| System boundaries | Architecture has been explained; no learner trace yet | Describe one Run checkout request across UI/API/Node/database/engine |
| Runtime validation | Example introduced; no independent response | Explain why valid JSON can violate a consumer's required record shape |
| Missing versus zero | Requirement taught; no learner prediction yet | Distinguish a legitimate zero measurement from an absent one without truthiness mistakes |
| Event/ingestion/cutoff time | Worked lesson available; no independent prediction | Explain use of late-arriving evidence at a historical cutoff |
| Python edge cases | No submission | A01 code/tests or pseudocode, including invalid values and timezone-aware comparisons |
| Research evaluation | Initial material available; not assessed | Later explain independent incident groups, training-only preprocessing and abstention/coverage |
| MCAR/MAR/MNAR, imputation and advanced topics | Scheduled, not assessed | Complete their roadmap exercises when prerequisites are ready; no presumed deficiency or mastery |

## Revision schedule — relative, not an automation

At the next reply: answer the first three prompts in the assistant's session response, with confidence and references used. Then attempt A01 when ready; pseudocode is acceptable as a first attempt. Do not solve all ten diagnostic questions in one sitting if that is overwhelming.

After the submitted solution is reviewed: same-session correction plus one unaided variation. One day after review: recall the data flow and zero/missing distinction without notes. Three days after review: predict a new late/stale/skewed-timestamp case and explain the decision. Seven days after review: reproduce a small classification example and explain why schema validity is not health or causal proof.

These are proposed study intervals anchored to a future actual review, not dates of completed study or scheduled reminders. Adjust once weekly availability is known.

## Next session and assessment policy

Start by reviewing the user's submitted answers/A01 code, not by restarting discovery or automatically repairing ingestion. Give specific feedback and hints, record assistance level, run appropriate tests on an actual submission and invite revision. Assess architecture, validation, time, missingness and evaluation separately with the published 0–3 coaching rubric only when evidence exists.

Continue to T02/T03 integration only after relevant exercise/review gates are met. Faculty rubric and weekly capacity remain unconfirmed. Suggested documentation commit for this session: docs: track Day 1 learning progress and revision checkpoints. No commit created.
