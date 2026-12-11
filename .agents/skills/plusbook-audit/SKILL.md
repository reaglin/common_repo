---
name: plusbook-audit
description: Performs a full 4-pillar QA audit (code, UI/UX, book text/examples, and interactive features) on a PlusBook repository and writes REVIEW_NOTES.md.
---

# PlusBook Audit Workflow

When asked to audit a PlusBook repository (e.g., `AccountingPlus`):

1. **Freshness, Context & Scope Check:**
   - Ensure the target repository is on its latest remote commit (`git fetch` / `git pull --ff-only` if clean and behind) before reviewing.
   - Read the target repository's `CLAUDE.md`, README, `SPEC.md` (if present), and recent `git log -n 5` / `git status` to understand its architecture and recent changes.
   - Verify alignment with the shared PlusBooks docs in the parent directory.
   - **Check if `<TargetRepo>/REVIEW_NOTES.md` already exists:**
     - **If it does NOT exist (Round 1):** Run the full 4-pillar audit (steps 2–4 below).
     - **If it ALREADY exists (Round N re-review):** Default to an incremental re-review (unless the user asks for another full 4-pillar audit):
       1. Read the existing `REVIEW_NOTES.md` and note the last reviewed commit hash.
       2. Re-verify every prior open or partially fixed issue against the current code, content, tests, and live UI/screenshots.
       3. Inspect commits and files changed since the last reviewed commit (`git log <last-commit>..HEAD --stat`) and test affected areas for regressions or newly introduced issues.

2. **Static Code & Content Inspection:**
   - Review source files for bugs, edge cases, and shared-resource violations (focused on prior open items and changed/affected areas during a re-review, or the full repo in Round 1).
   - Audit the book's prose, formulas, worked examples, and interactive exercise definitions for factual, mathematical, or formatting errors.
   - **For K–12 PlusBooks (`ES` / `MS` / `HS`):** Verify that each module provides richer visual support than college-level books — non-interactive labeled diagrams/images inside **Learn** tabs and interactive parameter-driven visualizers inside **Example** tabs for classic visual concepts (e.g., wavelength ↔ color spectrum, Doppler red/blue shift for light and sound, cycles, cross-sections), and flag text-only modules where a clear visual would materially aid student understanding.

3. **Live Execution & Interface Testing:**
   - Determine how the PlusBook runs (local web server/HTML file vs. desktop executable).
   - **If Web/HTML:** Start or open the app in the browser subagent, navigate through chapters and interactive widgets, test valid and invalid user inputs, and visually inspect the rendered layout.
   - **If Desktop Executable:** Build/run automated tests, launch/capture screenshots of key screens/states (especially areas touched by fixes or new changes), and visually inspect them for layout, clipping, or UX issues. (Also inspect any existing screenshots in the repo.)

4. **Write or Update Report, Push & Update Master Summary:**
   - **Round 1 (new `REVIEW_NOTES.md`):** Write `<TargetRepo>/REVIEW_NOTES.md` using the exact severity and category format specified in `GEMINI.md`.
   - **Round N (existing `REVIEW_NOTES.md`):**
     - Preserve all original findings verbatim; do **not** delete prior items.
     - Under each prior open/partial item, add an inline status bullet:
       `- **Status (Round N, YYYY-MM-DD, `<commit>`):** [FIXED] / [PARTIALLY FIXED] / [STILL OPEN] — brief verification evidence.`
     - Append a new `## Round N Review (YYYY-MM-DD, commit `<hash>`)` section at the **end** of `REVIEW_NOTES.md` containing: (a) a short verification & test summary (counts fixed, partially fixed, still open, and new), and (b) any **new issues** found in Round N using the standard `- **[SEVERITY] [CATEGORY] Short Title**` format (grouped under `### Critical`, `### Major`, `### Minor` as needed).
   - Verify only `REVIEW_NOTES.md` changed, then commit and push it to the target repository.
   - Update `C:\Users\Ron\Source\repos\REVIEW_NOTES_SUMMARY.md`: mark verified items `[x]` (with verification date/commit) or `[~]`, update the dashboard row (`Last Reviewed`, `Report Commit`, `Skill / Round`, `Open / Total`, totals), update cross-repo patterns if applicable, and append any newly discovered Round N items to the repo's itemized checklist.
   - Summarize fixed items, remaining open items, and new Critical/Major findings in your terminal response once saved and pushed.