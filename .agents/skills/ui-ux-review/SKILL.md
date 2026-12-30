---
name: ui-ux-review
description: Evaluate software usability through a cognitive walkthrough and a separate Nielsen heuristic evaluation. Use for UI/UX reviews, task friction, first-use and recurring workflows, experience-level comparisons, and PlusBook usability reports. For subject accuracy or lesson sufficiency alone, use the relevant content review.
---

# UI/UX review

Produce evidence that helps a developer decide what to change, what to preserve and how to verify the result. Default to review and reporting. Keep fixes, plan edits and publishing within the user's explicit scope.

## Required review passes

Every UI/UX review includes a cognitive walkthrough and an independent Nielsen heuristic evaluation. Record each pass separately, even when it finds no defects. Complete the walkthrough judgments before beginning the heuristic inspection. Reconcile findings only after both passes. Keep any gaps visible in the report.

## Establish the review

- Identify the requested product, version, platform and scope. Follow applicable workspace instructions. Check the local branch, relevant remote revision and dirty files. Record the build actually inspected. Resolve discrepancies in isolation where possible. Preserve concurrent work.
- For a PlusBook, read [the book protocol](references/plusbooks.md). For other portfolio apps, consult the applicable project rules, manual tests and shared usability checklist.
- Read product decisions and constraints first. Form an independent account of the experience before comparing prior issue lists. A known design decision may have a measurable cost. Explain the cost without reopening settled choices by default.
- Inventory entry points, screens, controls, state changes and available evidence. Write tasks as outcomes a real user wants, without giving away control names. Specify starting data, prior knowledge and an observable success condition. Include first use, a return visit, repetition, and recovery from a plausible mistake or interruption. Adapt to the requested scope.
- Prefer a runnable build, isolated synthetic data and existing test harnesses. Avoid real purchases, external submissions and changes to personal records. Record what you could run. If limited to source or captures, trace the same tasks as far as evidence permits and identify exactly what remains to test.

## 1. Execute the cognitive walkthrough

Start at the user's entry point. Find the intended action sequence in the actual product. Walk it one decision at a time, including intermediate states, alternatives, completion and return. Before using implementation knowledge to explain a step, describe what the user can perceive there. At **every step** answer all four questions for each experience level being evaluated. On the shared comparison task, evaluate every decision for novice, intermediate and advanced users.

1. **Goal** — Will the user form the right immediate goal? What do they expect next?
2. **Notice** — Can they discover and reach the required action with their input method?
3. **Match** — Will the words, location and state connect that action to their goal? What competing action also seems plausible?
4. **Feedback** — After acting, can they tell what changed, whether it worked, and how close they are to finishing?

Record yes, uncertain, no or untested for each, with the cue or missing evidence. Distinguish ambiguous cues from an unobserved state. At a breakdown, follow the likely wrong turn, look for recovery, then resume the intended path if possible. Record any help or intervention needed. Never score an assisted completion as independent. Mark unreachable later steps. Check whether visible success agrees with the resulting state, including after reopening when relevant.

## 2. Compare three levels of product experience

Repeat a common task from comparable starting states under each knowledge assumption. Keep subject knowledge and permissions fixed for the comparison. Then vary the scenario to expose distinct needs. Do not equate software experience with age, subject expertise, disability or teacher status.

| Level | Prior experience | Additional test |
|---|---|---|
| Novice | Knows the goal and ordinary device conventions, no product vocabulary | Start unaided. Find a safe first action, interpret the first result and correct an error without losing work. |
| Intermediate | Has completed the usual path but may have forgotten details | Return after a break. Find unfinished work, transfer a familiar pattern to another screen and recover from a changed setting. |
| Advanced | Knows the normal path and uses it frequently | Repeat with changed inputs or destinations. Try efficient navigation, keyboard operation, comparison, reversal and interruption without losing context. |

For each level state the likely interpretation of a specific cue, resulting behavior, consequence and confidence. Include a successful interaction worth preserving where supported. Describe predicted perceptions as hypotheses unless backed by participant evidence. Give a neutral observation task that could disprove an important prediction. Avoid fabricated quotes, completion rates or timings.

Compare actions, repeated prompts, context switches, lost inputs and recovery steps where observable. Identify tradeoffs, such as guidance that helps once but interrupts every repeat. Prefer a change that preserves the easiest first path while reducing repeated effort. A missing shortcut alone does not establish a problem.

## 3. Perform a separate heuristic evaluation

Start again from the screen and state inventory. Set the walkthrough findings aside and inspect the interface against H1 through H10, including screens and states outside the task paths. For example, a successful save path can miss a disabled Save button with no explanation. Document what the independent inspection covered beyond the walkthrough or explain why the scope offered no additional states. Include empty, busy, disabled, invalid, canceled, completed and restored states where present. For each heuristic record the screen or state checked, evidence, and finding IDs or a bounded result (supported, untested or inapplicable with reason). Do more than attach codes to walkthrough failures.

| ID | Nielsen heuristic | Inspect |
|---|---|---|
| H1 | Visibility of system status | Selection, busy state, saved vs pending, stale results |
| H2 | Match between the system and the real world | Familiar terms, units, sequence and symbols |
| H3 | User control and freedom | Back, cancel, undo, exit and retained work |
| H4 | Consistency and standards | Same action across screens, platform conventions |
| H5 | Error prevention | Constraints, defaults, duplicate actions and consequences before commitment |
| H6 | Recognition rather than recall | Hidden prerequisites, cross-screen memory and available choices |
| H7 | Flexibility and efficiency of use | Keyboard paths, repeat work, avoidable re-entry and unnecessary prompts |
| H8 | Aesthetic and minimalist design | Visual hierarchy, competing actions, density, whitespace and legibility |
| H9 | Help users recognize, diagnose and recover from errors | Plain cause, specific remedy, preserved input and retry |
| H10 | Help and documentation | Local examples, context-sensitive help, discovery and return |

Cross-check accessibility throughout. Try keyboard-only completion, focus order and restoration, accessible names and announcements, scaling, contrast, non-color cues, and alternatives to dragging, motion or sound. Use the product's supported sizes and themes. Identify input-specific blockers even when a pointer route works.

## 4. Verify and report

Use [the report format](references/report.md). Trace suspected issues to their source and check contrary evidence, defaults, feature flags, alternate paths and version differences. Group repeated causes with affected locations and counts. Keep severity separate from evidence strength. Compare earlier reviews now, distinguishing new evidence, confirmations, regressions and resolved items. If no comparison was possible, say so.

Before delivery, check that every scoped task has a result or explicit gap, each experience level has a grounded interpretation, every heuristic has a disposition, and every actionable finding has reproducible evidence and a retest. A clean sampled path cannot establish that the whole product is usable.

## 5. Save the review for handoff

For every PlusBook review, including a single book or partial review, write a self-contained Markdown report to the portfolio root under `CODEX_REVIEW/UI_UX/<repository>.md` unless the user specifies another destination. Create the directory as needed. Follow the book protocol for revisions and the index. Include the implementation handoff in the report even when the findings require further verification.

Reopen the saved report and check that another AI can locate the reviewed code, reproduce each issue and evaluate a proposed fix without this conversation. Verify index links and finding IDs. Return links to the saved report and index and disclose any coverage or sharing limits. A local file in an ignored folder is available on this machine only unless separately shared.
