---
name: plusbook-feedback
description: Records and summarizes outside reviewers' feedback on a PlusBook in the book's own feedback/ folder (verbatim submissions, a per-book summary of points), and keeps the cross-book summary in docs/REVIEWER-FEEDBACK.md. Use when Ron passes on reviewer feedback for any book. Collect only: nothing is changed in the book until Ron says to start.
---

# PlusBook reviewer feedback

Rule: `docs/PLUSBOOK-RULES.md`, "Reviewer feedback" (Ron, 2026-12-22). Reviewers' feedback is **collected and summarized
first; changes wait for Ron**. Subjects differ in what they need, so each book keeps its own summary and the cross-book
file compares, it does not merge.

## Each book's folder

```
<BookRepo>/feedback/
  README.md                         what the folder is, how to add (written by the script)
  SUMMARY.md                        the book's points, themes and status (kept up to date by hand)
  received/YYYY-MM-DD-<reviewer>.md one file per submission, the reviewer's words as given
```

The folder is part of the book's repo and is committed with the book (never only local).

## When feedback arrives

1. **Scaffold** (makes the folder if missing, then a dated submission file to fill in):
   `python -X utf8 .agents\skills\plusbook-feedback\scripts\new_feedback.py <BookRepo> --prefix HH --reviewer reviewer-01 --role "High school history teacher"`
   (`--prefix` is the point ID prefix, the book code in capitals; needed only the first time. `--date` defaults to today.
   `--scope` says what was reviewed, e.g. "Interface; Module 1".)
2. **Paste the reviewer's words unchanged** under "The reviewer's words" in the new file. Fix nothing, not even spelling,
   except obvious proper names noted as `[sic: Harrapa]`; keep the reviewer's headings.
3. **Break it into points** in the same file: one row per point with an ID (`HH-F12`, numbered on from SUMMARY.md, never
   reused), the point in a line, where it lives (file, generator, widget, tab), the **layer** (`book`, or `core` when the fix
   is in Learning Core's `PlusBookWindow` and so reaches every PlusBook, or both) and a **category**:
   Interface · Explanation · Visuals · Primary sources · Interactives/Tools · Exercises · Assessment · Alignment to goals ·
   Accuracy · Accessibility · Other. Look at the code or content enough to say where it lives; do not fix it.
4. **Update the book's `feedback/SUMMARY.md`**: add the points to its table, link the submission, and revise "Themes" (what
   more than one reviewer, or more than one module, says). Note when a point probably applies beyond the part reviewed.
5. **Update the cross-book summary `docs/REVIEWER-FEEDBACK.md`** (root repo): the book's row in "Books", and any theme that
   now shows in more than one book, with the subjects that raised it. Keep subject differences visible (a lab science and a
   history book may want opposite things).
6. Add one line to the book's `docs/DEVELOPMENT-PLAN.md` section "Reviewer feedback" (make it if missing) pointing at the
   folder. Status stays ⚠️ open; only Ron marks anything done.
7. Commit only these files in the book repo (and the root file in the root repo); `git add <paths>`, never `-A`.

## Privacy

Reviewers are named by a code (`reviewer-01`, numbered per book) and a role, not by name, email or school, unless Ron
says otherwise for that reviewer. Some PlusBook repos are public (e.g. PLCPlus); check with `gh repo view <repo> --json
visibility` and never put names in a public repo. Feedback that came through the private feedback form stays out of the
public review-questions page.

## Not this skill

- Reviewer *questions* (public, website): `docs/PLUSBOOK-RULES.md`, "In Active Review"; `docs/review-questions.json`.
- AI audits (Codex, Astra, Claude): `REVIEW_NOTES.md` and the `plusbook-audit` skill.
