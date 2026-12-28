# Rules every PlusBook follows

Moved out of the root `CLAUDE.md` on 2026-12-17, word for word (Ron: the root file routes; the rules live here). The rules
added to `CLAUDE.md` before the move but not yet committed (teacher or professor, Florida courses W.20, education levels,
W.18 Standards tab, K–12 diagrams, W.19 Resources tab) were copied in on 2026-12-18 at Ron's word. A PlusBook
also follows every rule in `docs/PROGRAM-RULES.md`.

**Every release on the new Learning Core (3.x) is numbered 3.x.x.x** (Ron, 2026-12-09).

## The rules

PlusBooks are free on the Store (some Parts are paid add-ons), accompany a real course taught by a teacher or professor, and use only
original content (CC BY-NC-SA sources are linked, never copied or given to the AI).

- **Courses named are Florida's; adapt them (Ron, 2026-12-11):** a PlusBook that names courses says, in Start here and on every
  Part page, that they come from Florida's Statewide Course Numbering System (SCNS) and course guides, and that users adapt the
  materials to their own course. The book's softwareplus.ai page lists the courses, says the same, and says the full course guides
  are at FloridaCourseRepo.com and further guidance on the site. A course and its with-lab version (CAI2100, CAI2100C) are one course:
  one column in the outcome tables. Plan row W.20 in each book.
- **Glossary tool (Ron, 2026-12-28):** "All books should have a Glossary tool." Every PlusBook has the Glossary among its Tools, in a window
  of its own. From Learning Core 3.6.15 `PlusBookWindow` adds it by itself; a book that registers its own tools adds `GlossaryWindow.Tool(...)`
  at its next release (`LearningCore\docs\MIGRATING-TO-NEXT-CORE.md`).
- **Education levels & naming prefixes (Ron, 2026-12-10):** Every PlusBook declares one of four levels in `LearningCore` metadata (shown on the Start screen, `Help ▸ About`, Study Guide/Certificate exports, and `softwareplus.ai` filtering):
  - **Elementary** (grades 1–5): `ES` prefix (e.g., `ESEarthScience+`, repo `ESEarthSciencePlus`).
  - **Middle School** (grades 6–8): `MS` prefix (e.g., `MSEarthScience+`, repo `MSEarthSciencePlus`).
  - **High School** (grades 9–12): `HS` prefix (e.g., `HSEarthScience+`, repo `HSEarthSciencePlus`).
  - **College** (undergraduate & graduate): no prefix (all college PlusBooks).
- **K–12 Standards & Standards tab (W.18, Ron, 2026-12-10):** Elementary, Middle School, and High School PlusBooks collect and document applicable US state standards (plus national anchors like NGSS/CCSS) using the `k12-state-standards` skill, ship a machine-readable `standards-map.json` + `docs/standards/` documentation, and display a dedicated **Standards** tab showing aligned standards per item/module and searchable by state/code.
- **K–12 Visual Examples & Diagrams (Ron, 2026-12-10):** Elementary (`ES`), Middle School (`MS`), and High School (`HS`) PlusBooks require substantially richer visual diagrams and interactive concept examples than college-level books. Audit every module specifically for classic visual phenomena (e.g., wavelength ↔ color / electromagnetic spectrum, Doppler red/blue shift showing wavelength compression when approaching and stretching when receding for both light and sound, cycles, cross-sections, force/energy diagrams): place **non-interactive labeled diagrams/images** directly inside the **Learn** tab, and build **interactive parameter-driven visualizers** inside the **Example** tab so students can see relationships change live.

The window requirements, each a row
W.n in every book's plan, added to published books with their next version and to new books from their first
(details in `LearningCore\docs\PLUSBOOK-FEATURES.md`):

- W.1–W.5 the window's room (parts that fold, PlusBook Tools row, path and help fold, colours per part); W.8 the path
  hides left; W.9 My notes and Ask the AI (optional) on separate tabs; W.10 feedback about a page; W.11 Fold the parts;
  **W.12 a Print tab**; **W.13 the outcomes mapped to the course guides** (`docs/OUTCOMES.md` and `outcome-map.json` from the
  book's outcomes script; model Circuits+ `tools/make_outcomes.py`; gaps are listed for the instructor, not treated as
  faults); W.13b where each outcome is met (book codes in `LearningCore\docs\OUTCOME-MAP.md`); **W.14 every screen fits
  1280 × 720** (model Instrumentation+'s `ScreenFit`); **W.15 a splash screen within 3 s** with the PlusBook logo candidate B
  (model Robotics+); W.16 a Feedback tab; W.17 the start-up fix into the Learning Core; **W.18 Education Level metadata &
  K–12 Standards tab** (for `ES`/`MS`/`HS` PlusBooks); **W.19 a Resources tab** (Ron, 2026-12-11; planned, added with each book's
  next round): external links on the book's topics — websites, YouTube videos, books (title, author, publisher, ISBN, a link only if
  the book has a site), equipment with vendors.
- **A written Part that is not on sale yet is "Locked", never "In development"** (Ron, 2026-12-24): 🔒 "Locked: not on sale yet"
  in the program (Learning Core 3.6.10 or later), the listing and the website. "In development" is only for a Part still to be
  written. Checked at every release and update (`plusbook-release` step 0a.6).
- Ron reviews every 4–6 modules; each batch gets a UX and a subject-accuracy review first. The `plusbook-release` skill
  covers taking a book to the Store.
- **Every PlusBook is a Course Resource on floridacourserepo.com for every course it can serve** (Ron, 2026-12-11: *"The
  PlusBooks are resources for a large number of courses in the FloridaCourseRepo.com - these should be added in every case as
  a resource on the site whenever they can be used as a resource."*). Each book's softwareplus.ai page is listed on the courses
  in its outcome map and on related catalog courses (those open "Developed for <course> with application to this course"); a course may list
  several books.
  The list is `CIATLE-REPO\Tools\resources\plusbooks.json`; `python resources\plusbook_listings.py check` / `apply` (from
  `CIATLE-REPO\Tools`). Checked at every release (`plusbook-release` go-live step 7) and monthly by the Task Scheduler task
  "FCR PlusBook listings (monthly)" (report in `CIATLE-REPO\Tools\logs\`). A new book gets its entry when it is written.

## In Active Review: open questions go on the website (Ron, 2026-12-18)

Ron: *"It is unlikely that there will be unanimous consent to any of the possible decisions. We will use your recommendations in
all cases, but we will keep the questions open … none of the books is ever 100% complete. All the books are subject to
improvement and revision and we have a mechanism to provide that feedback already built into the books … This will be part of
the rules of the website, that as we produce the books, we also leave the unanswered reviewer questions on the website. We did
this with BMPFast and it was successful."* And: *"We are going to need to have a review questions page for each book. We will
make the active questions public, and point out that there are active questions on each book in the feedback form."*

- **A question no one reviewer can settle does not hold the book up.** The book applies Claude's recommendation (the choice
  marked *How the book does it now*), and the question **stays open**: it says how the book presents it and that this is a
  decision point that can change. The book's `docs/REVIEW-LIST.md` row reads "In active review: applied <choice>; website
  question N", not "Decided".
- **Every PlusBook has a public page of active review questions**, `softwareplus.ai/<folder>/review-questions/`, made from
  the book's `docs/review-questions.json` by `SoftwarePlus\tools\review-questions\build_review_questions.py` (its docstring
  gives the file's shape). Each question: what it asks, where in the book, the background, the choices with the one the book
  uses now marked, and under it a **public thread of answers** (Ron, 2026-12-18): anyone may answer there, each answer shows
  after Ron approves it, and a link under each question still sends a private answer through the feedback form. Reviewer
  questions are not feedback: they gather views on how to approach a question. A question's number is never reused; a decided
  one moves to "Questions decided" with who decided and when.
- **Reviewers** (Ron, 2026-12-18): anyone may answer; a person asks to become a reviewer on softwareplus.ai/reviewers/ (affiliations,
  expertise), Ron approves, and their personal reviewer link makes their answers appear at once. Approved reviewers get full access
  to every Part of the books they review. The For Reviewers page explains feedback (private) vs reviewer questions (public).
- **The answers inform the book's batches**: before each batch, run `SoftwarePlus\tools\review-questions\collect_answers.py
  <book>\docs\review-questions.json`; it writes `docs/review-answers.md` (every answer, public or private, under its question).
- **"In active review" is a book status**: a published book with open questions. No book is ever 100% complete; every page
  says so and points to the book's own Feedback tab. The book's softwareplus.ai page and its PlusBooks row show the status and
  link the questions page.
- **The feedback form points to them**: when it is opened for a book with open questions, it says how many and links the page
  (`site/feedback/review-questions.js`, written by the same script).
- **With every batch** (and every release), new open questions go into `review-questions.json` with the batch, the page is
  rebuilt and deployed (`SoftwarePlus\deploy.ps1 -Only <folder>,feedback/review-questions.js`), and the answers in
  `docs/review-answers.md` are weighed at the next batch. Questions only Ron can answer (prices, Store, his own hand tests) stay on the REVIEW-LIST and off
  the page.

## Reviewer feedback (Ron, 2026-12-22)

Ron: *"We are going to collect more feedback from reviewers before starting on changes. It is also likely that different
subjects have different needs. The idea is to compile and summarize the feedback from the reviewers."*

- **Every PlusBook keeps its reviewers' feedback in its own repo**, in `feedback/`: `received/YYYY-MM-DD-<reviewer>.md` (the
  reviewer's words unchanged, then its points), `README.md`, and `SUMMARY.md` (every point with an ID `<CODE>-F<n>`, where it
  lives, layer `book` or `core`, category, status; and the themes). Committed with the book, never only local.
- **Collect and summarize; change nothing** until Ron says to start. Points stay ⚠️ open; only Ron marks one done.
- **The cross-book summary is `docs/REVIEWER-FEEDBACK.md`**: one row per book and the themes with the subjects that raised
  them. Subjects differ: a fix for one subject is not assumed for others, and a `core` fix (the shared window) waits for
  feedback from more than one subject.
- **Reviewers are named by code and role** (`reviewer-01`), not by name, email or school, unless Ron says otherwise; some
  PlusBook repos are public.
- How: the `plusbook-feedback` skill (`.agents\skills\plusbook-feedback\SKILL.md`); its `scripts/new_feedback.py` makes the
  folder and a dated submission file. Reviewer *questions* (public, the website) are the section above; AI audits stay in
  `REVIEW_NOTES.md`.

## Florida course guides (floridacourserepo.com)

Every PlusBook follows the Florida course guides. A course without a guide is requested on the site (public
`POST /api/v1/guide-requests`, 5 per hour per IP; the site drafts them at 4 AM Eastern, held ones go to Ron's
`CIATLE-REPO\decide-requests.cmd`). Save each guide as `docs/sources/<CODE>.md` with a `docs/sources/COURSE-SURVEY.md`
(models: `ArtificialIntelligencePlus\docs\sources\`; `EducationFoundationsPlus\tools\request_guides.sh` and
`save_guides.sh` request and save them). The site's own rules: `CIATLE-REPO\Tools\CLAUDE.md`.
