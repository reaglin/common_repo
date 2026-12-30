# Usability report format

Use the product name, scope, date and revision in the heading or opening lines. Make the first page useful to someone deciding what to fix. Keep detailed traces in an appendix when needed.

## Decision summary

State what users can accomplish, the most consequential breakdown, who encounters it, and what to preserve. Prioritize by task impact, reach, recurrence and recovery cost. Count unique findings by severity. Separate unresolved risks from verified defects.

## Evidence and coverage

Record build or source revision, differences from current remote, OS, viewport, scale, theme, input methods, profile and access state as available. List scope totals, examined items, sampled IDs, exclusions and reasons. Distinguish the following evidence.

- **Interaction** — actual actions and resulting states, with build and reproduction steps.
- **Render** — capture, size and state. A screenshot supports claims about that frame only.
- **Source or test** — file and line, symbol, item ID or test name and result. Code can establish behavior on a traced path. It cannot prove a user noticed a cue.
- **Participant evidence** — anonymized observations supplied or collected with permission. Separate reported perceptions from reviewer predictions.

## Cognitive walkthrough

For each task state the starting conditions, goal, success criterion and outcome by level. Use completed unaided, completed with help, blocked, or untested for observed runs. Label modeled outcomes explicitly. Never turn a simulation into a claim about real participants.

Include this key with the step ratings so readers can interpret each judgment.

- **Goal** — Will the user form the right immediate goal?
- **Notice** — Can they discover and reach the required action with their input method?
- **Match** — Will the words, location and state connect that action to their goal?
- **Feedback** — After acting, can they tell what changed, whether it worked, and how close they are to finishing?

| Task / step / level | Visible cue and intended action | Goal | Notice | Match | Feedback | Result, wrong turn or recovery | Evidence / issue |
|---|---|---|---|---|---|---|---|

Use Y, ?, N, U for yes, uncertain, no, untested. Explain uncertain ratings and identify the evidence needed to resolve untested steps. Share rows across levels only when the judgments match. Record the earliest breakdown and what happens afterward.

## Experience comparison

| Level | Likely interpretation and cue | Behavior and impact | Strength to preserve | Improvement and how to test it |
|---|---|---|---|---|

Compare the same outcome for novice, intermediate and advanced users. Add a confidence judgment with its basis and a neutral validation task for important predictions. Include any tradeoff across groups.

## Heuristic evaluation

Describe the independent inspection, including any states the walkthrough did not reach. Complete every row with a finding, a supported result, or a reason the check was untested or inapplicable.

| Nielsen heuristic | Screen and state | Evidence | Result or issue IDs |
|---|---|---|---|
| H1 · Visibility of system status | | | |
| H2 · Match between the system and the real world | | | |
| H3 · User control and freedom | | | |
| H4 · Consistency and standards | | | |
| H5 · Error prevention | | | |
| H6 · Recognition rather than recall | | | |
| H7 · Flexibility and efficiency of use | | | |
| H8 · Aesthetic and minimalist design | | | |
| H9 · Help users recognize, diagnose and recover from errors | | | |
| H10 · Help and documentation | | | |

Include accessibility evidence and remaining checks. Keep successful checks specific to the conditions assessed.

## Prioritized findings

Give each distinct cause a stable ID. Identify whether the walkthrough, heuristic evaluation or both uncovered it. Link applicable steps, heuristics and checklist rules. Keep one finding ID when both passes expose the same cause. A finding unique to the heuristic pass needs no invented walkthrough step. For each finding include the following details.

- Severity, affected users and task, recurrence, recovery cost and confidence.
- Starting state, steps, expected and actual behavior, precise evidence locator, and affected locations.
- Likely user consequence, proposed change, responsible component and a pass/fail retest. Check the fix preserves other experience levels.
- Prior review relationship where known. Separate evidence of the symptom from a suspected cause.

Use the portfolio scale for PlusBooks. **4** blocks a task or teaches an incorrect result. **3** invites hesitation, guessing or misreading. **2** creates friction or inconsistency. **1** is polish. Use local severity conventions if different. Explain borderline ratings. A serious unverified risk deserves a targeted test. Exclude it from confirmed defect counts.

## Implementation handoff

For PlusBooks, include a work queue ordered by impact and dependencies. Link each ID to its detailed finding in this report. Use stable IDs such as `HSPhysicsPlus-UX-001`. Retain IDs across reviews and never reuse an ID for a different issue.

| Finding | Next action | Owning repository and source location | Recommended change or decision | Acceptance test |
|---|---|---|---|---|

- Use **Verify**, **Implement** or **Decide** to distinguish an unconfirmed risk, a supported correction or a design question. These are recommendations. The receiving AI must follow the user's authorization and applicable repository instructions.
- Give repository-relative paths, symbols or content IDs and the reviewed commit. Identify the editable generator where relevant. If ownership is uncertain, give the next diagnostic step. For shared Learning Core issues, list confirmed affected books separately from possible impact.
- Make each acceptance test executable from the report. Include setup, actions, expected observable result and a regression check for behavior worth preserving. Cite existing test commands where verified. Provide manual steps when automation is unavailable.
- Tell the receiving AI to compare the current revision with the reviewed revision and reproduce the issue before editing. Record subsequent verification evidence separately from the original observation. Avoid private profile data, machine-specific paths and dependencies on chat history.

If there are no actionable findings, say so and list outstanding checks without inventing work.

## Remaining decisions and tests

Give a short ordered list of verification steps with expected outcomes. Include unresolved design choices and any separate content referrals. For series reviews, distinguish shared fixes from title-specific changes. Omit empty administrative sections.
