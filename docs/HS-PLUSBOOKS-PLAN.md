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
| HSFineArts+ | `HSFineArtsPlus` | 9NQT3G3BFN4B | Reserved, single durable add-on pending | [Claude audit ready](../HSFineArtsPlus/docs/REVIEW-LIST.md) · local codex/fine-arts 2b0c16f · Learning Core 3.5.5 |
| HSEarthScience+ | `HSEarthSciencePlus` | 9P8LP2JXNVFN | In the Microsoft Store | **v3.0.1 published** (2026-12-15) |
| HSPhysics+ | `HSPhysicsPlus` | 9MXR9SW8NBXR | Attention needed (rejected 1000.2.4) | **Scheduled release Dec 17** (the same submission, resubmitted); its add-on after it is live |
| HSBiology+ | `HSBiologyPlus` | 9NVBBW6Q7JMM | In certification | **Uploaded, waiting for status; goes to Dec 18 if denied**; its add-on after it is live |
| HSPersonalFinance+ | `HSPersonalFinancePlus` | 9P7GW5DMGPC1 | Draft (pricing, properties, IARC answers done) | [Review complete locally](../HSPersonalFinancePlus/docs/TOPIC-REVIEW.md). Rebuild the 3.0.0 draft after merging the corrections. |
| HSMathematics+ | `HSMathematicsPlus` | 9PGXJVRNQ9XL | 3.6.0 live 2026-12-20 (tag `v3.6.0`); in active review; 3 add-ons to submit | [Review complete locally](../HSMathematicsPlus/docs/TOPIC-REVIEW.md). Rebuild the 3.0.0 draft after merging the corrections. |
| HSHistory+ | `HSHistoryPlus` | 9NLPGTSSHJS8 | Draft; 2 add-ons created | [Astra review complete](../HSHistoryPlus/docs/TOPIC-REVIEW.md) · local branch, ready for independent review |
| HSGovernment+ | `HSGovernmentPlus` | 9N0JH90HWMKP | 3.6.0 prepared 2026-12-21 (first release); Part II add-on 9NG4QKR3ZHD9 created | [Astra review complete](../HSGovernmentPlus/docs/TOPIC-REVIEW.md) · Ron: hand-test, WACK, upload · Tool 10 awaits civics teacher |
| HSChemistry+ | `HSChemistryPlus` | 9PGKNBT8MMX0 | 3.6.0 prepared 2026-12-22 (first release); Part II add-on 9N8JTJ7M589Z created | Ron: hand-test, WACK, upload |
| HSHealth+ | `HSHealthPlus` | 9P85D6W2CBDB | Not started | [Pushed for Claude review](../HSPlusBooks_Status.md) · Ron seeking a health teacher for emergency guidance review |
| HSEnglish+ | `HSEnglishPlus` | 9NZ992PB1BW6 | Not started | [Pushed for Claude review](../HSPlusBooks_Status.md) |
| HSEconomics+ | `HSEconomicsPlus` | 9MTLHQSXG7VT | Not started | [Pushed for Claude review](../HSPlusBooks_Status.md) |
| HSComputerScience+ | `HSComputerSciencePlus` | 9P2GLLT5K97X | Not started | [Pushed for Claude review](../HSPlusBooks_Status.md) |
| HSHumanGeography+ | *(no repo)* | 9P9PV8165XKS | Not started | name reserved only (not in Ron's list) |
| HSPsychology+ | *(no repo)* | 9MXSVLKGVPLN | Not started | name reserved only (not in Ron's list) |

Submission order once a book is ready (one per day): HSPhysics+ Dec 17 → HSBiology+ Dec 18 if denied → the books whose
improvements are finished, in the order they finish → each app's add-ons, one per day, after the app is live. Release details:
`docs/HS-PAID-PARTS-RELEASE-PLAN.md`; versions: `RELEASES.md`.

## 2. The improvements (every HS book)

**Ron, 2026-12-15.** Review independently even after another AI has reviewed the book. A single new correction is worth recording. Retrieve the latest work, verify reported errors, then correct and test confirmed errors on the book branch. Ask Ron about improvements of uncertain value.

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

[Branch and review handoffs](../HSPlusBooks_Status.md) · [Neon request files](../CODEX_REVIEW/IMAGE_REQUESTS/README.md). Claim work here first.

| Tool | Book | Scope | Started | Finished / results |
|---|---|---|---|---|
| Astra | All 13 HS titles | UI/UX reports on isolated evidence, no book edits | 2026-12-19 | 2026-12-19 · [reports](../CODEX_REVIEW/UI_UX/README.md) |
| Astra | All 13 HS titles | Visualization briefs on isolated snapshots, no book edits | 2026-12-19 | 2026-12-19 · [briefs](../CODEX_REVIEW/VISUALIZATION/README.md) |
| Astra | HSFineArts+ | New five-discipline high school PlusBook, standards, studio tools and 3.5 audit copy | 2026-12-16 | 2026-12-16 · [93 lessons](../HSFineArtsPlus/docs/LEARNING-PATH.md) · ac44313 local |
| Astra | HSFineArts+ | Integrate Neon splash and two lesson figures | 2026-12-16 | 2026-12-16 · 2b0c16f local · audit copy rebuilt |
| Astra | All 13 HS titles | Read-only [public question review](../CODEX_REVIEW/PUBLIC_REVIEW_QUESTIONS/README.md), no book edits | 2026-12-18 | 2026-12-18 |
| Astra | HSPersonalFinance+ | improvements (interactivity first) | 2026-12-15 | 2026-12-15 · [Review](../HSPersonalFinancePlus/docs/TOPIC-REVIEW.md) · dfd57c1 local |
| Astra | HSMathematics+ | Prepublication review from aaf99a5 | 2026-12-15 | 2026-12-15 · [Review](../HSMathematicsPlus/docs/TOPIC-REVIEW.md) · 332f3a8 local |
| Astra | HSBiology+ | Prepublication review from 43a2346 | 2026-12-15 | 2026-12-15 · [Review](../CODEX_REVIEW/HSBiologyPlus/docs/TOPIC-REVIEW.md) · a8a6c5e local |
| Astra | HSPhysics+ | Prepublication review from c9fa627 | 2026-12-15 | 2026-12-15 · [Review](../CODEX_REVIEW/HSPhysicsPlus/docs/TOPIC-REVIEW.md) · a092d24 local |
| Astra | HSEarthScience+ | Prepublication review from 24bb1c2 | 2026-12-15 | 2026-12-15 · [Review](../HSEarthSciencePlus/docs/TOPIC-REVIEW.md) · 21495c0 local |
| Astra | HSHistory+ | Topic review from 5336732 on codex/history-prepublication | 2026-12-15 | 2026-12-15 · [161 topics](../HSHistoryPlus/docs/TOPIC-REVIEW.md) · b698f59 local |
| Astra | HSHistory+ | Maps and interactivity · codex/history-prepublication from ca5abf8 | 2026-12-15 | 2026-12-15 · [Map pass](../HSHistoryPlus/docs/TOPIC-REVIEW.md) 5336732 local |
| Claude | HSPhysics+, HSBiology+ | Store follow-up only (resubmission, add-ons) | 2026-12-15 | |
| Claude | HSPersonalFinance+ | Claude review of Astra's work + move to Learning Core 3.5 (3.5.0), in a worktree on `main` | 2026-12-15 | 2026-12-15 · review: correct, nothing to fix · 3.5.0 on core 3.5.4 · `c731618` pushed · hand-test copy `manual-test\latest\` for Ron |
| Claude | HSMathematics+, HSHistory+, HSChemistry+, HSGovernment+, HSEarthScience+, HSBiology+ | Claude review of Astra's work since Claude's 2026-12-14 review + move to Learning Core 3.5 (3.5.x), worktrees on `main` | 2026-12-15 | 2026-12-15 · all six on 3.5.0 (core 3.5.4), pushed, hand-test copies in each repo's `manual-test\latest\` · Math, Chemistry, EarthScience, Biology: correct, nothing to fix · History: linkages, m25.4.q1, Tool 1 Shang event fixed · Government: m21.2 keys, explanations, 28.1 seats, slider accessibility fixed · Biology: 0.1 tab tour in the 3.5 order · privacy sections for Math, History, EarthScience, Biology committed (not deployed) · Ron: hand-test round 3.5.0 |
| Claude | HSComputerScience+, HSEconomics+, HSEnglish+, HSHealth+ | First Claude pre-release review (never reviewed by Claude) + fixes + Learning Core 3.5 | 2026-12-15 | 2026-12-15 · reviewed and fixed, pushed (each repo's `REVIEW_NOTES.md`): Store IDs set, stable exercise seeds, wrong keys/tools fixed · not yet on 3.5: each still needs plan, packaging, hand-test guide, privacy page · Ron decided 2026-12-16: real state codes where verified, else the national framework (CSTA, CCSS, NHES); build the paid Parts; write real labs before release; post the privacy pages · 2026-12-16: privacy pages live for all four; add-ons created and filled in (CS+ Part II 9P7RBN70WZBJ; English+ Part II 9NH3DB4HTBZW, III 9PL6S56RXWMF, IV 9MXHVWQTZPFV), every section Complete with icons, each submitted after its app is live; real standards codes and real labs done; all four on 3.5.0 with release kits (packaging, Store art, screenshots, plan, MANUAL-TESTING, STORE-SUBMISSION), pushed; found and fixed: paid Parts unlocked for everyone (CS+, English+), Learn figures shown as raw text (CS+, Health+, English+); help pages live; teacher keys moved to docs/teacher-keys/ (Ron 2026-12-16); CS+ and English+ on Learning Core 3.5.5 (I have a promotional code…); Health+ waits for a health teacher's review, rating 12+ · Ron: hand-test round 3.5.0 of each |
| Astra | HSGovernment+ | Integrate Neon 001 and check the packaged lab | 2026-12-15 | 2026-12-15 · local `8752266` · 25 tests passed |
| Astra | HSGovernment+ | Prepublication topic review on `codex/government-prepublication` from `0a8b060` | 2026-12-15 | 2026-12-15 · local `6bd85a4` · [97 topics](../HSGovernmentPlus/docs/TOPIC-REVIEW.md) |
| Astra | HSChemistry+, HSHealth+, HSEnglish+, HSEconomics+, HSComputerScience+ | Verify and push local corrections for Claude | 2026-12-15 | 2026-12-15 · [Five pushed revisions](../HSPlusBooks_Status.md) |
| Claude | HSHealth+ | Tool 2 Nutrition: per-nutrient 5/20 audit with good/normal/bad colours, daily reference moved left, 100+ foods by category (Ron, 2026-12-16) | 2026-12-16 | 2026-12-16 · pushed `0464c99`; Ron: hand-test round "Tool 2 Nutrition" |
| Claude | HSHistory+ | Tools for the 12-17 release (Ron, 2026-12-16): Root Causes explanation, Data Lab line chart, empire peak population, Charter timeline, DBQ Lab purpose, CCOT cell explanations; manual-test\latest moved to the root | 2026-12-16 | 2026-12-16 · pushed `2cae069`, `448aa2e`; package rebuilt (Ron: WACK again on it); hand-test copy `manual-test\HSHistoryPlus.exe`, round "Tools for the first release" |
| Claude | HSMathematics+ | Real plots in every plotting Tool and Example (axes, gridlines, scale numbers, axis labels) — Ron 2026-12-17, the next publish | 2026-12-17 | 2026-12-17 · pushed (plan row I.1, `PlotTests`); hand-test copy `manual-test\HSMathematicsPlus.exe`, round "Real plots"; then Ron's Grapher notes (gridlines, "Label: [picker]" rows, equation above the plot) in all ten Tools, pushed 2026-12-17 (plan row I.2, round "Tool layout") |
| Claude | HSEconomics+ | Tools (Ron, 2026-12-17): Formulas as a category list on the left with every equation of a category on the right, typeset; Macroeconomic benchmarks as one more category; Monopoly plot axes; UX review of every Tool | 2026-12-17 | 2026-12-17 (`9297cc0`, pushed; Ron hand-tests MANUAL-TESTING "Tools: Formulas and graphs") |
| Claude | HSBiology+, HSChemistry+, HSComputerScience+, HSEarthScience+, HSEnglish+, HSGovernment+, HSHealth+, HSHistory+, HSPersonalFinance+, HSPhysics+ | UX review (ux-reviewer) of every Tool and its fixes, as done for HSMathematics+ and HSEconomics+ (Ron, 2026-12-17) | 2026-12-17 | 2026-12-17, all pushed: Biology `52054f1`, Chemistry `f077d04`, CS `417148c`, EarthScience `68297b3`, English `a5326a6`, Government `130bda3`, Health `50f0cff`, History `e0cae7d`, PersonalFinance `bd0601d`, Physics `949e1d6`; each book's plan has a "Tools UX round" section (⚠️) and questions for Ron, and MANUAL-TESTING a "Tools UX round (2026-12-17)" |
| Claude | HSMathematics+ | Release prep (Ron, 2026-12-18: reviewers ready, release today): Learning Core 3.6.3, tests, hand-test copy, Store package | 2026-12-18 | 2026-12-18 · 3.6.3 pushed `659747e`, shots `c69de66`; version 3.6.0 `dfe914f`, package 3.6.0.0; Ron: WACK passed, uploaded; Partner Center filled in by Claude; **submitted by Ron 2026-12-18, in certification** (`a464b64`); add-ons after go-live |
| Claude | HSHealth+ | Learning Core 3.6.3 and a hand-test copy for Ron today (Ron, 2026-12-18: may release later today) | 2026-12-18 | 2026-12-18 · pushed `f3ff442`; hand-test copy `manual-test\HSHealthPlus.exe` (08:47); no package yet |
| Claude | HSPersonalFinance+ | 3.6.0 release prep to a hand-test copy (Ron, 2026-12-20): Learning Core 3.6.3, generators up to date, Part/Module header pictures, Astra UX findings, quiz cues, review question, gates, hand-test copy; no package | 2026-12-20 | 2026-12-20 · local commits `6096024`…`271f08d` (not pushed) · 3.6.0 on core 3.6.4 (pictures drawn by the core, book's copy deleted), generators already reproduce the content, 22 header banners, 6 quiz cues fixed, review question 2 (not deployed) · hand-test copy `manual-test\HSPersonalFinancePlus.exe`, round "3.6.0 release (2026-12-20)" · Ron: hand test, then approve the package |
| Claude | HSBiology+, HSChemistry+, HSEarthScience+, HSEnglish+, HSGovernment+, HSHealth+, HSHistory+, HSMathematics+, HSPersonalFinance+ | Move to Learning Core 3.6.6 + hand-test copy, no package until Ron reviews (Ron, 2026-12-22) | 2026-12-22 | 2026-12-22 · all nine on 3.6.6, pushed: Biology 3.6.1 `f045a21`, Chemistry 3.6.1 `6602ba7`, EarthScience 3.6.0 `2aa9863`, English 3.6.1 `cb0c43a`, Government 3.6.1 `fc88423`, Health 3.6.0 `c589309`, History 3.6.1 `625c4ae`, Mathematics 3.6.2 `bfe8c88`, PersonalFinance 3.6.1 `c3c2899` · hand-test copies in each `manual-test\` · Ron: review, then the packages (after Neon's artwork) |
| Claude | HSComputerScience+, HSFineArts+ | Move to Learning Core 3.6.7 + hand-test copy (Ron, 2026-12-23: "Prepare manual test of HSComputerScience+, HSFineArts+, and MusicTheory+. I am going to publish those.") | 2026-12-23 | 2026-12-23 · both 3.6.0 on 3.6.7, pushed: ComputerScience `9e333bb`, FineArts `ba60fcb` (core draws the pictures; FineArts lacks add-on, release sheet, site pages, Store art) · Ron: hand-test round "3.6.0 (Learning Core 3.6.7)" of each |
| Claude | HSPhysics+ | **Skipped for now (Ron, 2026-12-21):** "The naming between HSPhysicsPlus and PhysicsPlus is what I think caused the confusion in the store." Ron decides what to do, possibly renaming Physics+ to CollegePhysics+ | 2026-12-21 | waiting for Ron |
| Claude | HSBiology+ | 3.6.0 release prep (Ron, 2026-12-21: "prepare HSBiologyPlus next"; HSPhysics+ skipped for now): Learning Core 3.6.5, Neon's Part/Module banners, links in the Part pages' tables, quiz fairness, gates, review question, hand-test copy, package | 2026-12-21 | 2026-12-21 · pushed `0d3303e`; hand-test copy `manual-test\HSBiologyPlus.exe`; package `artifacts\store\HSBiologyPlus_3.6.0.0_x64_bundle.msixupload` read back; ⚠️ Ron: hand-test, WACK, upload |
| Claude | HSMathematics+ | 3.6.1 release prep (Ron, 2026-12-21: "HSMathematics+ is the next one, even though it had a recent release", the Neon headers order): Learning Core 3.6.5, Neon's 39 Part/Module banners, gates, review question, hand-test copy, package | 2026-12-21 || 2026-12-21 · prepared, pushed `f8d5fa2`; submitted 2026-12-21, in certification |
| Claude | HSHistory+ | 3.6.0 release prep (Ron, 2026-12-21: after HSMathematics+, the Neon headers order): Learning Core 3.6.5, Neon's 36 Part/Module banners, gates, review question, hand-test copy, package; 3.5.0 go-live done the same day | 2026-12-21 || 2026-12-21 · prepared, pushed `4ac5e2f`; Ron: hand-test, WACK, upload; add-ons waiting for Ron's word |
| Claude | HSGovernment+ | 3.6.0 first-release prep (Ron, 2026-12-21: "Prepare HSGovernment+ next. HSGovernment+ is a new release."): Part II add-on created (9NG4QKR3ZHD9) and locked from day one, Learning Core 3.6.5, Neon's 22 banners, Store packaging, art, screenshots, site pages (help, privacy, review page), hand-test copy | 2026-12-21 | 2026-12-21 · prepared, pushed `d94aa2d`; Ron: hand-test, WACK, upload |
| Claude | HSChemistry+ | 3.6.0 first-release prep (Ron, 2026-12-22: "Prepare the next release", after HSGovernment+ in the Neon headers order): Part II add-on, locked from day one, Learning Core 3.6.5, Neon's banners, Store packaging, art, screenshots, site pages, hand-test copy | 2026-12-22 | 2026-12-22 · prepared, pushed `71ba8b8`; site deployed (SoftwarePlus `18a97ab`); Ron: hand-test, WACK, upload |
| Claude | HSEconomics+ | 3.6.0 first-release prep (Ron, 2026-12-22: "You can also start preparing HSEconomics for a release"): Learning Core 3.6.6, Neon's 21 banners, 3–4 highlighted worked examples in each of the eight model Tools (Ron's rule of 2026-12-22), gates, screenshots, site page, hand-test copy, package. Book `94b2cd4`, site `dcd0d9c`; package `HSEconomicsPlus_3.6.0.0_x64_bundle.msixupload` (88.8 MB) read back. ⚠️ Ron: hand test (round 3.6.0), WACK, upload; Formulas Tool worked examples (R36.5) | 2026-12-22 | done, not submitted |

## 4. softwareplus.ai

Each book's page and the PlusBooks page show its status (Available / Coming soon). The status list on
`softwareplus.ai/plusbooks/` is updated by Claude with `SoftwarePlus\deploy.ps1` when a status changes (never by hand).
