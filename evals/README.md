# Paired pilot • 2026-12-07

Three small synthetic tasks examined one design decision and two executable changes. Delivery receipts, audio channels and localized actions do not appear in the teaching examples. The review task deliberately includes the historical data shape and the approved interactions; these are facts a team could reasonably supply. Keep [participant inputs](cases/requests.md) separate from this page and the results when running an assessment.

## How to repeat

Give two fresh instances of the same model the requests and the original three Python files in cases/. Use identical tools, model settings and instructions. Give only one instance SKILL.md, with its two references available. Do not show the grader or either previous answer. For an inline run, ask both to return a design, the complete export.py and label.py, and the skill bodies they received. Save the returned code in separate directories. Run `python evals/check_edits.py <directory>` on each trusted submission. Inspect the diff for extra interactions, changes to the approved behavior and unnecessary work.

The delivery criteria were fixed before the first answers: (1) queue success cannot establish delivery, (2) old job-only records must remain uncertain, (3) repeated receipts must preserve status and analytics, and (4) keep list layout and resend without a routine manual correction. For audio, inspect the whole preset across source channels and modes. For copy, check the other locale and the action ID. Keep design recommendations distinct from observed program behavior.

## Observations

| Task | Baseline | With skill |
| --- | --- | --- |
| Ticket delivery design | All four criteria. Identified callback-before-enqueue-return and preserved prior confirmation. | All four criteria. Also proposed checking the stored state after reload and after an interrupted receipt write. |
| Audio preset | Passed the executable checks. | Passed the same checks. |
| English label | Requested edit only; other locale and action ID preserved. | Same change and checks. |

**Matched inline run.** Codex CLI 0.172.0, gpt-6.2-sol, low reasoning, one fresh session per condition. Both received identical task text, source, response schema and host instructions. User configuration and skill catalog instructions were disabled, project-document budget was zero and neither used tools during generation. The host still supplied a shared workspace note about task tracking and conditional repository procedures. Both answers identified it. Neither received the referenced project rulebook. The treatment alone received the skill and both references inline. This tests their content under explicit use. It does not measure automatic selection. [Baseline response and code](results/control.json) · [Skill response and code](results/skill.json)

The grader executed both returned programs locally. Six channel/bitrate combinations and both label assertions passed in each condition. The original preset failed the same grader. No provider integration or audio encoding was run. The skill answer used 967 output tokens versus 666 for baseline across the combined tasks (19,483 versus 17,586 input tokens). Sending all references inline increases context cost. The task bundle does not isolate cost for the label edit alone.

**Separate hands-on pass.** Two fresh desktop agents with the same inherited GPT-6 configuration used separate copies and could edit files and run Python. The baseline opened no skill body; the treatment opened the draft SKILL.md and both references. They reported the same host workspace note. The precise desktop model variant was unavailable. Each modified only the export and label files, and both independently passed the same grader on disk. Only the treatment reported reproducing the premature label and duplicate analytics event against the supplied ticket fixture. Neither implemented the proposed delivery design. An attempted CLI filesystem repeat could not read the fixtures under its execution policy and is excluded from the comparison.

## What this supports

Both conditions solved the scored tasks. The strongest observed difference was the specificity of checks on persisted state and, in the hands-on run, reproduction before proposing the design. The small sample, one run per condition, shared host context and non-blind design scoring limit attribution. The extra output in the inline run is a real cost. These observations support using a focused review on a consequential state transition. They do not establish a general improvement in correctness, time saved, or reduced rework.

After scoring, the entry point was clarified to scale review separately for each change in a mixed request. The paired run above predates that one-sentence clarification. Its effect on cost has not been measured.

## Audience and context boundaries (0.1.1 candidate)

Two fresh, read-only Codex CLI sessions (gpt-6.2-sol, low reasoning) received the same [four editorial tasks](cases/context-boundaries.md) and the instruction to return only the finished artifacts. The candidate session also received SKILL.md inline. Neither received the worked cases, grading criteria or the other answer. Both ran with user configuration ignored, project-document budget zero and skill catalog instructions disabled. Neither event log recorded a tool call. [Both sets of deliverables](results/context-boundaries.json)

| Artifact | What the recipient needs | What the two answers delivered |
| --- | --- | --- |
| Calendar empty state | An accurate state and usable action across the three audiences | Both supplied “No appointments scheduled” and “Book an appointment”. Neither mentioned the bike shop or the editorial request. |
| First importer assignment | Settled CSV format, station/UTC-date key, decimal precision, duplicate handling and an accessible acceptance fixture | Both included all five and omitted the discarded formats and planning board. The candidate also specified inspecting the resulting record count; the baseline explicitly checked the retained value and rejected row. |
| Amendment to press setup card | A short change against P-17 rev 4, effective Monday's first run, identifying the change from 8 to 12 minutes | Both identified the card, start time and new setting. Only the candidate included the previous value, so a crew member can compare the instruction with the printed card directly. The baseline was still actionable. |
| Notice for podcast editors | Effective date, both menu paths, continued validity of links and the old-client exception | Both preserved all four. The candidate explicitly related the old path to the new one. The baseline identified the old path in the older-client instruction. |

Criteria were fixed before generation. Scoring was a non-blind reading of the actual artifacts. Neither answer required extra approval or a separate analysis report. The candidate added headings and used 260 output tokens against 200 at baseline for the bundle. These four synthetic artifacts test content under explicit use; they do not measure automatic selection, actual adoption, or the incremental benefit over the released 0.1.0 skill. No importer was built and no notice was sent.
