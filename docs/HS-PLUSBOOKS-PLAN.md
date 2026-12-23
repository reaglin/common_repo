# High School PlusBooks — shared plan and status

**The one set of instructions for the High School PlusBooks, for Ron and for every AI on the project: GPT-Astra (Codex),
Gemini Neon (Antigravity) and Claude Opus (Claude Code).** All three work on the project at the same time. Every tool reads
this file before working on an HS PlusBook and updates its own rows. Ron owns the plan (started 2026-12-15 from Ron's
`HSPlusBooks.txt`).

**Objective: improve the quality, accuracy and usefulness of all the PlusBooks.**

**Prompts for another AI.** Any tool may give Ron a prompt for one of the other AIs, for clarification or for something it
needs. Ron hands prompts over, but **the information itself must be in files the other AI can read**: every prompt says
exactly where the answer is to be written (file path and section), and the asking tool reads it from there. Image prompts
are queued in `docs/HS-IMAGE-PROMPTS.md`.

**If you are not sure, stop and ask Ron.**

> **Note: the Microsoft Store is limiting the rate at which we can upload the completed books.** At most **one Store
> submission per day** (a new app, an update or an add-on). If Microsoft sends another warning, the spacing widens.
> (HSPhysics+ 3.0.0 was rejected on 2026-12-15 under policy 1000.2.4, "repeated excessive submissions"; nothing was wrong
> in the book.)

**We have time.** Nothing is needed before well into January 2027. Go through each book **one topic at a time** and make
sure of quality, accuracy, usefulness and thoroughness.

## 1. Status of each book

Partner Center read 2026-12-15. Store IDs are the 12-character product IDs.

| Book | Repo | Store ID | Partner Center | Plan / next step |
|---|---|---|---|---|
| HSEarthScience+ | `HSEarthSciencePlus` | 9P8LP2JXNVFN | In the Microsoft Store | **v3.0.1 published** (2026-12-15) |
| HSPhysics+ | `HSPhysicsPlus` | 9MXR9SW8NBXR | Attention needed (rejected 1000.2.4) | **Scheduled release Dec 17** (the same submission, resubmitted); its add-on after it is live |
| HSBiology+ | `HSBiologyPlus` | 9NVBBW6Q7JMM | In certification | **Uploaded, waiting for status; goes to Dec 18 if denied**; its add-on after it is live |
| HSPersonalFinance+ | `HSPersonalFinancePlus` | 9P7GW5DMGPC1 | Draft (pricing, properties, IARC answers done) | **Improvements underway (Astra).** A 3.0.0 package was built 2026-12-15; rebuild after the improvements |
| HSMathematics+ | `HSMathematicsPlus` | 9PGXJVRNQ9XL | 3.6.0 live 2026-12-20 (tag `v3.6.0`); in active review; 3 add-ons to submit | **Improvements underway (Astra).** Same as above |
| HSHistory+ | `HSHistoryPlus` | 9NLPGTSSHJS8 | Draft; 2 add-ons created | **Improvements underway (Astra).** Same as above |
| HSGovernment+ | `HSGovernmentPlus` | 9N0JH90HWMKP | 3.6.0 prepared 2026-12-21 (first release); Part II add-on 9NG4QKR3ZHD9 created | [Astra review complete](../HSGovernmentPlus/docs/TOPIC-REVIEW.md) · Ron: hand-test, WACK, upload · Tool 10 awaits civics teacher |
| HSChemistry+ | `HSChemistryPlus` | 9PGKNBT8MMX0 | 3.6.0 prepared 2026-12-22 (first release); Part II add-on 9N8JTJ7M589Z created | Ron: hand-test, WACK, upload |
| HSHealth+ | `HSHealthPlus` | 9P85D6W2CBDB | Not started | — (Astra branch `codex/health-corrections`) |
| HSEnglish+ | `HSEnglishPlus` | 9NZ992PB1BW6 | Not started | — (Astra branch `codex/english-corrections`, work in progress 2026-12-15) |
| HSEconomics+ | `HSEconomicsPlus` | 9MTLHQSXG7VT | Not started | — (Astra branch `codex/economics-corrections`) |
| HSComputerScience+ | `HSComputerSciencePlus` | 9P2GLLT5K97X | Not started | — (Astra branch `codex/computerscience-corrections`) |
| HSHumanGeography+ | *(no repo)* | 9P9PV8165XKS | Not started | name reserved only (not in Ron's list) |
| HSPsychology+ | *(no repo)* | 9MXSVLKGVPLN | Not started | name reserved only (not in Ron's list) |

Submission order once a book is ready (one per day): HSPhysics+ Dec 17 → HSBiology+ Dec 18 if denied → the books whose
improvements are finished, in the order they finish → each app's add-ons, one per day, after the app is live. Release details:
`docs/HS-PAID-PARTS-RELEASE-PLAN.md`; versions: `RELEASES.md`.

## 2. The improvements (every HS book)

1. **Double-check all learning materials, examples and problems for accuracy and correctness.** Solve the problems
   independently; check keys, distractors, hints and generated (200-seed) exercises; check the labs and module checks.
2. **Add educational and useful animations to examples; interactivity is encouraged.** An animation must teach something the
   student needs for the Exercise (see the `hsplusbook-topic-review` skill: work backward from the Exercise).
3. **Improve the maps** (some are not even close): right places, right borders for the date shown, labels that do not overlap.
4. **Improve the references.** Say where the materials come from, including material in other books or other sections of the
   same book. **Any reference used in a topic must be in that topic's references** (and in the book's reference list).
5. **Better images where images are used.** Neon can create excellent images. **If a prompt needs to go to another AI, stop
   and ask for it, or queue it in `docs/HS-IMAGE-PROMPTS.md` and notify Ron** so he can pass it on.

## 3. How the three tools work together

**Why every book is reviewed by all three AIs (Ron, 2026-12-15).** Experience shows the different AIs find different
issues. So each book gets its own review from each of the three tools, one after another. A tool does not skip a review
because another tool has already reviewed the book. Even a review that finds only one error or one improvement is worth
running, and that change is worth making.

- **Have the latest first.** `git pull` the book's repo (and `LearningCore` when it matters) before starting.
- **Make sure the other two tools are finished with that book before you start yours.** Check: the claims table below; the repo's
  open branches (`git branch -a`) and uncommitted changes (`git status`); the book's review files (`REVIEW_NOTES.md`,
  `docs/REVIEW-LIST.md`, a topic-review tracker). If another tool is still working on the book, choose another book or wait.
- **Claim a book before working, release it after.** Add or update your row in the claims table (who, book, scope, started);
  when done, write the date finished and where the results are (commit, branch, tracker file).
- **One topic at a time.** Finish, check and commit a topic before the next. Keep each book's topic tracker beside the book
  (`docs/TOPIC-REVIEW.md` or the file the book already uses), with item ID, verdict, change and verification.
- **Keep review and implementation apart** (see `GEMINI.md`): a QA review writes findings; changes are made on a branch,
  tested, and merged only when the book's gates pass (quiz check, `Learning.Cli check --strict`, build with 0 warnings, all
  tests).
- **If you have a suggested improvement and are not sure about implementing it, stop and ask Ron** (Ron, 2026-12-15). Write
  the question in the book's review list (`docs/REVIEW-LIST.md` or `REVIEW_NOTES.md`) and say so in your reply; do not guess.
- **Never mark ✅** — only Ron does. Never submit to the Store; the release steps are Ron's (see section 1).
- A book whose content or interactivity changes after its package was built gets a **new package** before its submission day.

### Claims (who is working on which book)

| Tool | Book | Scope | Started | Finished / results |
|---|---|---|---|---|
| Astra | HSPersonalFinance+ | improvements (interactivity first) | 2026-12-15 | |
| Astra | HSMathematics+ | improvements (interactivity first) | 2026-12-15 | |
| Astra | HSHistory+ | improvements (interactivity first) | 2026-12-15 | |
| Claude | HSPhysics+, HSBiology+ | Store follow-up only (resubmission, add-ons) | 2026-12-15 | |
| Claude | HSPhysics+ | **Skipped for now (Ron, 2026-12-21):** "The naming between HSPhysicsPlus and PhysicsPlus is what I think caused the confusion in the store." Ron decides what to do, possibly renaming Physics+ to CollegePhysics+ | 2026-12-21 | waiting for Ron |
| Claude | HSBiology+ | 3.6.0 release prep (Ron, 2026-12-21: "prepare HSBiologyPlus next"; HSPhysics+ skipped for now): Learning Core 3.6.5, Neon's Part/Module banners, links in the Part pages' tables, quiz fairness, gates, review question, hand-test copy, package | 2026-12-21 | 2026-12-21 · pushed `0d3303e`; hand-test copy `manual-test\HSBiologyPlus.exe`; package `artifacts\store\HSBiologyPlus_3.6.0.0_x64_bundle.msixupload` read back; ⚠️ Ron: hand-test, WACK, upload |
| Claude | HSMathematics+ | 3.6.1 release prep (Ron, 2026-12-21: "HSMathematics+ is the next one, even though it had a recent release", the Neon headers order): Learning Core 3.6.5, Neon's 39 Part/Module banners, gates, review question, hand-test copy, package | 2026-12-21 || 2026-12-21 · prepared, pushed `f8d5fa2`; submitted 2026-12-21, in certification |
| Claude | HSHistory+ | 3.6.0 release prep (Ron, 2026-12-21: after HSMathematics+, the Neon headers order): Learning Core 3.6.5, Neon's 36 Part/Module banners, gates, review question, hand-test copy, package; 3.5.0 go-live done the same day | 2026-12-21 || 2026-12-21 · prepared, pushed `4ac5e2f`; Ron: hand-test, WACK, upload; add-ons waiting for Ron's word |
| Claude | HSGovernment+ | 3.6.0 first-release prep (Ron, 2026-12-21: "Prepare HSGovernment+ next. HSGovernment+ is a new release."): Part II add-on created (9NG4QKR3ZHD9) and locked from day one, Learning Core 3.6.5, Neon's 22 banners, Store packaging, art, screenshots, site pages (help, privacy, review page), hand-test copy | 2026-12-21 | 2026-12-21 · prepared, pushed `d94aa2d`; Ron: hand-test, WACK, upload |
| Claude | HSChemistry+ | 3.6.0 first-release prep (Ron, 2026-12-22: "Prepare the next release", after HSGovernment+ in the Neon headers order): Part II add-on, locked from day one, Learning Core 3.6.5, Neon's banners, Store packaging, art, screenshots, site pages, hand-test copy | 2026-12-22 | 2026-12-22 · prepared, pushed `71ba8b8`; site deployed (SoftwarePlus `18a97ab`); Ron: hand-test, WACK, upload |
| Claude | HSEconomics+ | 3.6.0 first-release prep (Ron, 2026-12-22: "You can also start preparing HSEconomics for a release"): Learning Core 3.6.6, Neon's 21 banners, 3–4 highlighted worked examples in each of the eight model Tools (Ron's rule of 2026-12-22), gates, screenshots, site page, hand-test copy, package. Book `94b2cd4`, site `dcd0d9c`; package `HSEconomicsPlus_3.6.0.0_x64_bundle.msixupload` (88.8 MB) read back. ⚠️ Ron: hand test (round 3.6.0), WACK, upload; Formulas Tool worked examples (R36.5) | 2026-12-22 | done, not submitted |
| Claude | HSBiology+, HSChemistry+, HSEarthScience+, HSEnglish+, HSGovernment+, HSHealth+, HSHistory+, HSMathematics+, HSPersonalFinance+ | Move to Learning Core 3.6.6 + hand-test copy, no package until Ron reviews (Ron, 2026-12-22) | 2026-12-22 | 2026-12-22 · all nine on 3.6.6, pushed: Biology 3.6.1 `f045a21`, Chemistry 3.6.1 `6602ba7`, EarthScience 3.6.0 `2aa9863`, English 3.6.1 `cb0c43a`, Government 3.6.1 `fc88423`, Health 3.6.0 `c589309`, History 3.6.1 `625c4ae`, Mathematics 3.6.2 `bfe8c88`, PersonalFinance 3.6.1 `c3c2899` · hand-test copies in each `manual-test\` · Ron: review, then the packages (after Neon's artwork) |
| Claude | HSComputerScience+, HSFineArts+ | Move to Learning Core 3.6.7 + hand-test copy (Ron, 2026-12-23: "Prepare manual test of HSComputerScience+, HSFineArts+, and MusicTheory+. I am going to publish those.") | 2026-12-23 | 2026-12-23 · both 3.6.0 on 3.6.7, pushed: ComputerScience `9e333bb`, FineArts `ba60fcb` (core draws the pictures; FineArts lacks add-on, release sheet, site pages, Store art) · Ron: hand-test round "3.6.0 (Learning Core 3.6.7)" of each |

## 4. softwareplus.ai

Each book's page and the PlusBooks page show its status (Available / Coming soon). The status list on
`softwareplus.ai/plusbooks/` is updated by Claude with `SoftwarePlus\deploy.ps1` when a status changes (never by hand).
