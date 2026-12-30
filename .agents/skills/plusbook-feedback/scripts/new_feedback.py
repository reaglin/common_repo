"""Scaffold a PlusBook's feedback/ folder and add one reviewer submission file.

    python -X utf8 new_feedback.py <BookRepo> --prefix HH --reviewer reviewer-01 \
        --role "High school history teacher" [--date 2026-12-22] [--scope "Interface; Module 1"]
    python -X utf8 new_feedback.py <BookRepo> --prefix HH --init-only

Makes feedback/README.md, feedback/SUMMARY.md and feedback/received/ when missing (never overwrites them), then writes
feedback/received/<date>-<reviewer>.md for the reviewer's words and points. Refuses to overwrite a submission file.
See ..\\SKILL.md for the method.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

README = """# Reviewer feedback — {book}

Outside reviewers' feedback on this book, collected and summarized before any change is made (Ron, 2026-12-22; rule in
`..\\..\\docs\\PLUSBOOK-RULES.md`, "Reviewer feedback"; method in `..\\..\\.agents\\skills\\plusbook-feedback\\SKILL.md`).

- `received/YYYY-MM-DD-<reviewer>.md` — one file per submission: the reviewer's words as given, then its points.
- `SUMMARY.md` — every point (IDs `{prefix}-F<n>`, never reused), the themes, and their status.
- The cross-book summary is `..\\..\\docs\\REVIEWER-FEEDBACK.md`.

Reviewers are named by code and role, not by name. Nothing here is applied until Ron says so; only Ron marks a point done.
"""

SUMMARY = """# Reviewer feedback summary — {book}

Points from every submission in `received/`. Layer: `book` (this repo) or `core` (Learning Core's `PlusBookWindow`, every
PlusBook changes). Status ⚠️ open until Ron decides; only Ron marks a point done.

## Submissions

| Date | Reviewer | Role | Scope | Points | File |
|---|---|---|---|---|---|

## Themes

(What more than one reviewer, or more than one module, raises. Fill in as feedback comes in.)

## Points

| ID | Point | Where it lives | Layer | Category | From | Status |
|---|---|---|---|---|---|---|
"""

SUBMISSION = """# {book} — feedback from {reviewer} ({date})

| | |
|---|---|
| Received | {date} |
| Reviewer | {reviewer} — {role} |
| How received | (Ron, by email / feedback form / meeting) |
| Scope | {scope} |
| Version reviewed | (not stated) |

## The reviewer's words

> (Paste unchanged. Keep the reviewer's headings.)

## Points

Numbered on from `../SUMMARY.md`; layer `book` or `core`; category from the skill's list.

| ID | Point | Where it lives | Layer | Category |
|---|---|---|---|---|
| {prefix}-F? | | | | |
"""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("book", type=Path, help="the book's repo folder, e.g. ..\\HSHistoryPlus")
    ap.add_argument("--prefix", help="point ID prefix (book code in capitals), needed when SUMMARY.md is new")
    ap.add_argument("--reviewer", help="reviewer code, e.g. reviewer-01 (no names)")
    ap.add_argument("--role", default="(role)")
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--scope", default="(what was reviewed)")
    ap.add_argument("--init-only", action="store_true")
    a = ap.parse_args()

    repo = a.book.resolve()
    if not repo.is_dir():
        print(f"no such folder: {repo}", file=sys.stderr)
        return 2
    book = repo.name[:-4] + "+" if repo.name.endswith("Plus") else repo.name  # HSHistoryPlus -> HSHistory+
    fb = repo / "feedback"
    (fb / "received").mkdir(parents=True, exist_ok=True)

    prefix = a.prefix
    summary = fb / "SUMMARY.md"
    if not summary.exists() or not (fb / "README.md").exists():
        if not prefix:
            print("--prefix is needed to create the folder (e.g. HH)", file=sys.stderr)
            return 2
    for path, text in ((fb / "README.md", README), (summary, SUMMARY)):
        if not path.exists():
            path.write_text(text.format(book=book, prefix=prefix), encoding="utf-8", newline="\n")
            print(f"created {path}")
    if a.init_only:
        return 0

    if not a.reviewer or not re.fullmatch(r"[a-z0-9-]+", a.reviewer):
        print("--reviewer is needed: a code in lower case, e.g. reviewer-01 (no names)", file=sys.stderr)
        return 2
    try:
        dt.date.fromisoformat(a.date)
    except ValueError:
        print(f"--date must be YYYY-MM-DD, got {a.date}", file=sys.stderr)
        return 2
    if not prefix:
        m = re.search(r"IDs `([A-Z0-9]+)-F", (fb / "README.md").read_text(encoding="utf-8"))
        prefix = m.group(1) if m else "XX"
    out = fb / "received" / f"{a.date}-{a.reviewer}.md"
    if out.exists():
        print(f"already there, not overwritten: {out}", file=sys.stderr)
        return 1
    out.write_text(SUBMISSION.format(book=book, reviewer=a.reviewer, role=a.role, date=a.date, scope=a.scope,
                                     prefix=prefix), encoding="utf-8", newline="\n")
    print(f"created {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
