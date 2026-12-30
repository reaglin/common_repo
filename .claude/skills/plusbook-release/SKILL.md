---
name: plusbook-release
description: Takes one of Ron Eaglin's PlusBooks (CollegeAlgebra+, Accounting+, MusicTheory+, HumanAnatomy+, GeneralChemistry+, CollegeCalculus+, PLC+, AppliedDatabase+, PythonProgramming+, DataStructures+, WebDevelopment+, Statistics+ …) from "ready" to "live" on the Microsoft Store — the paid Part's add-on, the package, Partner Center's forms filled in with Claude in Chrome, the submission, and the go-live steps (softwareplus.ai page, home tile, apps.json, RELEASES.md, tag). Use it whenever Ron asks to release, publish, submit, ship or update a PlusBook on the Store, create or submit a Part's add-on, fill in Partner Center for a book, or says a book is live — even if he doesn't say "release".
argument-hint: "<book> <version>   e.g. MusicTheory+ 1.1.0"
---

# Releasing a PlusBook to the Microsoft Store

A PlusBook release touches four places that must agree: the book's repository, Partner Center, softwareplus.ai and the
portfolio's `RELEASES.md`. This skill walks them in order, stopping where only Ron can act. It was written from the releases of
Accounting+ 1.0.0, MusicTheory+ 1.1.0 and HumanAnatomy+ 1.1.0 (2026-11-27), when every form below was filled in and each
quirk found.

The book's own `docs/release/STORE-SUBMISSION.md` is the source of truth for its words (listing, features, captions, testers'
notes, privacy URL, identity, build command). Read it first; this skill says how to carry it out, not what to say.

## 0. Find where the book stands

From the arguments (or ask, if no book is named): read the book's `CLAUDE.md`, `docs/release/STORE-SUBMISSION.md` (§9 Partner
Center, §10 testers' notes, §11 listing copy, §12 after it is live), `docs/DEVELOPMENT-PLAN.md`'s release row and its
`..\RELEASES.md` row. Decide which kind of release this is:

| Kind | What happens | Order |
|---|---|---|
| **New product** (never on the Store) | full submission + (if it has a paid Part) its add-on | add-on created → its ID in the manifest → package → WACK → **app submitted** → once the app is live, **add-on submitted** (Partner Center refuses an add-on before its parent is published) |
| **Update adding a paid Part** to a live app | update submission + the Part's add-on | add-on created and filled in → ID in manifest → package → WACK → **hold Submit until the add-on can be submitted too**, then add-on and update together (Ron, 2026-11-27: nobody should see "Unlock Part II" without a working purchase) |
| **Plain update** (no new Part) | update submission | package → WACK → submit |

Tell Ron in two or three lines what kind it is, what is already done, and what you will do next.

## 0a. Release preparation: every book, every release (Ron, 2026-12-19)

Ron: *"any book that we prepare for release will go through all these steps in the preparation for release."* Before packaging,
check each step and do the ones still open. A book's plan section "Astra review + Neon images (2026-12-19)" and
`CODEX_REVIEW\CLAUDE_RESULTS_2026-12-19.md` show what was already done for it.

1. **Latest Learning Core.** Move the book to the newest core ("we will always bring a book to the latest version on any
   release"), version x.y.0 to match. If Learning Core has committed work that is not numbered yet, number and pack it first
   (bump `LearningCoreVersion`, tests, `build\pack.ps1`, record it in its plan) so the release ships on it (Ron, 2026-12-20:
   "number the next core now (3.6.4). We will be doing this on all the upcoming releases and updates"). Work through `LearningCore\docs\MIGRATING-TO-NEXT-CORE.md` for the book. Delete its own
   `illustration` renderer/validator copy and grapher "not graphed yet" code now in the core, and drop the hand-written
   "AI-generated illustration." caption prefix the core now prints.
2. **UX review findings.** Every Implement/Verify item for the book in `CODEX_REVIEW\UI_UX\<Repo>.md` (and any newer review)
   is fixed, or recorded with a reason; ⚠️ hand tests listed for Ron.
3. **Pictures.** Neon's pictures for the book are placed where they help, via `[[illustration: name; says …]]`, with text
   that matches the artwork and gives away no quiz answer. Every AI picture is marked AI-generated (the core does it) and has
   a reviewer question with the picture on the book's `docs/review-questions.json`. Build that page with
   `SoftwarePlus\tools\review-questions\build_review_questions.py` and deploy with `deploy.ps1 -Only <folder>,feedback/review-questions.js`.
   Part and Module header graphics (another session's work, 2026-12-19) are in place if made for the book.
4. **Fair quizzes.** `python -I -X utf8 LearningCore\tools\quiz_fairness.py <Repo>\content` prints `"fair": true`: glaring 0,
   and the right answer the longest and the shortest each about as often as chance (band 0.8×−3 … 1.25×+3), so neither "pick
   the longest" nor "pick the middle one" works. `--marked` must list nothing but harmless notes: no option may carry working,
   a mistake label or a hedge the others lack. The strict release gate (`learning-cli check --strict`) enforces fairness on
   the new core. Answer keys never change; edit quiz sources and regenerate.
5. **Reviewer feedback.** Weigh `docs/review-answers.md` (`SoftwarePlus\tools\review-questions\collect_answers.py`) and the
   reviewers' priorities Ron passes on.
6. **Locked, not "in development"** (Ron, 2026-12-24: "in development" gives "the impression that [they] have not been built";
   "This should be checked for any new releases (or updates) to books as they go out"). A Part that is written but waits for its
   add-on must show 🔒 **"Locked: not on sale yet"**; Learning Core 3.6.10 or later does it. Start the book and look at the path,
   a locked Part's page and one of its modules. Search the book's own words for "in development" (About, Start here, help, tools,
   the Store listing and testers' notes, the softwareplus.ai page and help) and change what describes a written Part. Only a Part
   whose modules are really not written keeps "In development"; its modules must be `outline` or `coming-later`, never `ready`.

## 1. The add-on (if the release sells a Part)

`references/partner-center.md` § "Add-on" has every field. Essentials: durable; product ID `partN-<short-title>`; $14.99 USD;
the listing description **at most 200 characters** in Ron's pattern — *"The second semester of …, Modules N to M, as shown in
the software, will be unlocked."*; the app's privacy answers and URL; the 300 × 300 icon `store\images\StoreLogo-300x300.png`.
The Store ID appears the moment the add-on is created — record it at once in the book's `STORE-SUBMISSION.md` §9a and plan.
Submit only when the kind-of-release order above allows it and the tax/payout profile is accepted; otherwise leave it filled
in and say why it waits.

## 2. The package

1. Put the add-on's Store ID in `content/<book>/manifest.json` (`parts` ▸ `addOn`) in place of `ADDON-ID-PENDING`, and in
   `manual-test\content\…` too; fix the `note` beside it. The packaging script refuses `ADDON-ID-PENDING`.
2. Build with the command in the book's `CLAUDE.md` (`packaging\make-msixupload.ps1 -IdentityName … -Publisher
   'CN=E88392BA-A722-4B3A-8372-04403A55AA63' -VerifyFamilyName -OutputDirectory artifacts\store`), in the background.
3. Check the built bundle holds what you think (unzip the `.msixbundle`, read the packaged `manifest.json`: version, `addOn`).
   An old package left in `artifacts\store` has fooled a release before.
4. **Ron runs WACK** (it needs administrator rights) **and uploads the package** — the browser tool cannot upload files over
   10 MB. Give him the exact path. Do not wait idle: fill in the forms meanwhile.

## 3. Partner Center (Claude in Chrome)

Load the `anthropic-skills:chrome-browser` skill first. Work in your own new tab; never reuse or close Ron's tabs. Follow
`references/partner-center.md`, section by section, for the kind of release. The parts that need care:

- **Pricing:** the currency box drops spaces when typed into — open it and pick **USD - United States** with `find`; then the
  price (Free = **0** for the app, **14.99** for an add-on); **Save draft**.
- **Age ratings (IARC):** answer from the book's §9; a paid Part means *digital purchases* **Yes** and then *random items*
  **No**. Ticking **"I agree to the IARC Terms of Use and am of the age of majority"** is an agreement in Ron's name: leave
  that box and its Save to Ron, and say so. An add-on of an unrated new app asks once: pick "does not require more restrictive
  ratings than its parent product".
- **Store listing:** replace (Ctrl+A) description, What's new, short description; check every feature against §11 and fix
  the ones that differ (old wording such as "more to come" is the usual leftover); search terms from §11 if the box is empty.
  Screenshots: remove the old ones (one click each, this draft only), upload the new ones **one file per upload** (a
  multi-file upload keeps only the first), then caption each **one at a time**: open its "Add image caption", `find` the
  dialog's textbox and OK, type, OK, wait 2 s. Batching captions loses some and sends keystrokes into other fields. Check the
  image in the dialog matches the caption (zoom) when the order could have shifted.
- **Additional Testing Information** (Supplemental info): replace with §10, Save description, look for "Successfully saved".
- If a page's screenshot or click fails with "Cannot access a chrome-extension:// URL", another extension's frame is over the
  page: reload it.

After each section, read the submission overview and confirm it says Complete/Updated.

## 4. Submit — only with Ron's word

Submitting sends the book to Microsoft and, once certified, to every user. Submit only when Ron has said to in this
conversation, the order in §0 allows it, his WACK passed, his package is uploaded and validated, and the IARC box is saved.
If anything is missing, list it and stop. After submitting, read the page back ("In certification", the pipeline at
Pre-processing) and report it.

## 5. Records (same turn as the work)

- Book repo: `STORE-SUBMISSION.md` checklist rows ☑ with the date; plan row ⚠️ with what happened (never ✅ — only Ron gives ✅);
  `CLAUDE.md` status line. Commit with the session's trailers and push (`git -c credential.helper= -c
  credential.helper='!gh auth git-credential' push`).
- `..\RELEASES.md`: the version's row (Submitted date, Status: Prepared / In certification / Live — no changes / Live —
  changed since; the version before marked Superseded when the new one is live). Local commit.
- New lessons about Partner Center go into `references/partner-center.md` here, so the next release has them.

## 6. Go-live (when Ron says it is live, or Partner Center shows it in the Microsoft Store)

`references/go-live.md`: the book's softwareplus.ai page says it is on the Store; the home page's PlusBooks tile; `site/apps.json`;
deploy only with `SoftwarePlus\deploy.ps1 -Status` first, then `-Only <folder>,apps.json,index.html -Reason "…"`; tag the
submitted commit `vX.Y.Z` and push the tag; `RELEASES.md` Live; plan, `CLAUDE.md` and `..\CLAUDE.md`; the book listed as a
Course Resource on every course it serves on floridacourserepo.com (`CIATLE-REPO\Tools\resources\plusbook_listings.py`, step 7
of go-live.md). For a paid Part also the
promotional codes for reviewers (Ron orders them in Partner Center).

**Active review questions** (`..\..\..\docs\PLUSBOOK-RULES.md`, "In Active Review"): a book that goes live with open reviewer
questions shows "In active review" on its page and PlusBooks row, links `<folder>/review-questions/`, and that page is rebuilt
from the book's `docs/review-questions.json` and deployed with the book's folder (`-Only <folder>,feedback,…`).

## What Ron does, always

WACK; uploading packages; the IARC terms box; anything that is his tax, payout, bank or identity; the final word to submit.
Ask him for each in one short list, with paths and the tab where each waits.
