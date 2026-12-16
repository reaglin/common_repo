# College PlusBooks · Learning Core 3.5 migration

Started 2026-12-16, after Astra's college review (`CODEX_REVIEW/College/README.md`; her branches `codex/college-review` are merged
into each book's main and pushed). Each book's next release is **3.5.0** on Learning Core **3.6.0** or later.

## Ron's decisions (2026-12-16)

- **Own windows:** the college books keep their own windows and take the 3.5 parts into them (tab groups, Next/Previous flow,
  Contribute and instructors' contributions, the promotional-code button). The parts are in Learning Core 3.6.0; how to wire them:
  `LearningCore/docs/OWN-WINDOW-3.5.md`.
- **Draft modules** (404 in 14 books) are marked `ready`: Astra's review plus Claude's 3.5 review count; Ron hand-tests each book.
- **Order:** the 14 books on Learning Core 3.4.4 first, then the four on 1.40 (PythonProgramming+, DataStructures+,
  WebDevelopment+, GeneralChemistry+).
- **Astra's learner-activity ideas** (`CODEX_REVIEW/CODEX_SUGGESTIONS_COLLEGE.md`) go into each book's plan for later.
- **Store:** every book prepared; submitted one a day on the schedule below (Ron submits).

## Splash art from Neon (Ron, 2026-12-16)

Neon is painting a splash for each PlusBook into `Neon_Images\` (`<Repo>-splash.png` 960 × 540 with the title and the "a PlusBook"
logo drawn in; `<Repo>-splash-art.png` 1920 × 1080 without words). Each becomes the book's splash, and the art its Store hero image
and marketing picture, as it arrives: `docs/plusbook35-tools/neon_splash.py <Repo>` (step 6b of the agents' brief). Books finished
before their picture arrives get it at release preparation. HSFineArts+ (the first picture) waits for Astra's claim on that book
to end.

**All 18 college books' art finished 2026-12-16** (Ron: "we will use these for the Splash screens on the next release", i.e. 3.5.0).
Checked on one sheet: every title right, each with "Loading the book…" and the "a PlusBook" logo. Neon names two files by
product: `StatisticsPlus-*` (repo `Statsitle`) and `PythonProgrammingPlus-*` (repo `PythonPlus`); the script maps them.
Manufacturing+, PLC+ and CollegeAlgebra+ swap their drawn splash; Statistics+, AppliedDatabase+, HumanAnatomy+ and Accounting+ had
none (W.15) and gain one. The seven finished books are done (2026-12-16: Manufacturing `f028b76`, PLC `e8fc014`, CollegeAlgebra `bf655cd`, Statistics
`a99fb4f`, AppliedDatabase `21a8b8e`, HumanAnatomy `ac0cd1f`, Accounting `ea8e756`; hand-test copies rebuilt; each book's
`make-store-assets.ps1` now copies Neon's hero art when present); the books in progress do it as step 6b.

## The four "1.40" books (checked 2026-12-16)

PythonProgramming+, DataStructures+, WebDevelopment+ and GeneralChemistry+ were already moved to Learning Core 3.4.4 by Astra's merge
(`Connect Resources and correct college review findings`), so they follow the same brief as the other fourteen. Their folders hold
no earlier local edits beyond `__pycache__` noise and one line-ending-only change (GeneralChemistry+ `elements.json`); WebDevelopment+'s
stash is the same noise.

## Questions for Ron from the migration (2026-12-16)

All 18 books are on 3.5.0 / Learning Core 3.6.1, pushed, each with a hand-test round "3.5.0" in its `docs/MANUAL-TESTING.md`.

1. **Outcomes not asked in a module check (four books).** The strict release check wants every outcome in a check. Circuits+ added 17
   questions, Instrumentation+ 24, Robotics+ 37 (lab, advanced and optional outcomes); Physics+ added 5 for optional outcomes and took
   them out, because asking them makes them count toward mastery against its own rule (strict stays at 5). Suggested: Learning Core
   3.6.2 lets the check skip outcomes marked optional or "assessed in the lab"; then Ron decides whether the new questions stay.
2. **Tab rows swap at 1280 × 720** (every book): WPF moves the row holding the selected tab next to the page. Suggested fix once in
   Learning Core 3.6.2 (tab rows that don't reorder).
3. **"Teach with this book?…" invitation** shows to every student under each Example and Exercise: keep, or only with contributions?
4. **The "–" mark** means "nothing for this item" on a tab and "in development" on the path: keep, or another mark?
5. **Statistics+:** keep the generated Review page (outcomes, how to check yourself, the module check)?
6. **Next item always opens Learn** (WebDevelopment+ found it): before, My notes or Print stayed open. Confirm.
7. **Subject checks:** Robotics+ m3 q13 vs page 3.4 (tool length added vs "less the tool's length"), m4 q16 (lockout wording);
   WebDevelopment+ m14 q7 (ADA Title II dates "2026 to 2027"); CollegeCalculus+ new m8 q14, m16 q15.
8. **Licences to confirm:** javascript.info (terms say CC BY-NC-SA, GitHub says based on CC BY-NC 4.0); OpenDSA (MIT grant after "All
   rights reserved").
9. **A wrong key fixed:** Instrumentation+ live 2.0.0 m6 q15 (0.0074 vs 0.0077 mm), checked by Claude; fixed in 3.5.0.
10. **Ctrl+3 / Ctrl+4 swapped** in most books (Laboratory now before Exercise): each release's What's new says so; the books' help pages
    on softwareplus.ai (Robotics+, WebDevelopment+ named) are updated at release.
11. **Store status before the schedule:** several 2.0.0 versions still read "In certification" in RELEASES.md (MusicTheory+,
    HumanAnatomy+, Accounting+, PythonProgramming+, GeneralChemistry+; CollegeAlgebra+ 3.0.0): check Partner Center first.

## Tools

`docs/plusbook35-tools/`: `move35.py` (versions, manifest, bundled contributions), `docs35.py` (plan rows W.21/W.22/C.35, hand-test round,
CLAUDE.md), `privacy35.py` (privacy page section), `gates.sh` (tests, quiz check, strict content check).

## Books

| # | Book | Repo | Core before | Strict findings (Astra) | Status |
|---|---|---|---|---:|---|
| 1 | ManufacturingFundamentals+ | `ManufacturingFundamentalsPlus` | 3.4.4 | 0 | ⚠️ 3.5.0 on 3.6.1 pushed (`ba337c9`); 971 tests, strict 0; Ron: hand-test round 3.5.0 (`manual-test\ManufacturingFundamentalsPlus.exe`) |
| 2 | ArtificialIntelligence+ | `ArtificialIntelligencePlus` | 3.4.1 | 0 | ⚠️ 3.5.0 on 3.6.1 pushed (`0b66eba`); strict 0; Neon splash; Ron: hand-test round 3.5.0 (steps 1–9); 3.1.0 live since 2026-12-15; full App 137 + Wpf 61 rerun by Claude, pass |
| 3 | PLC+ | `PLCPlus` | 3.4.4 | 0 | ⚠️ 3.5.0 on 3.6.1 pushed (`fceb792`); 578 tests, strict 0; Ron: hand-test round 3.5.0 (`manual-test\PLCPlus.exe`); the instructors' review site needs regenerating at release |
| 4 | CollegeAlgebra+ | `CollegeAlgebraPlus` | 3.4.4 | 0 | ⚠️ 3.5.0 on 3.6.1 pushed (`56cadcd`); 748 tests, strict 0; Ron: hand-test round 3.5.0; held until 3.0.0 (in certification since 2026-12-10) is live |
| 5 | Statistics+ | `Statsitle` | 3.4.4 | 23 | ⚠️ 3.5.0 on 3.6.1 pushed (`f57d5f8`); 824 tests, strict 23 → 0; Ron: hand-test round 3.5.0; decide: keep the generated Review page (step 6)? |
| 6 | AppliedDatabase+ | `AppliedDatabasePlus` | 3.4.4 | 29 | ⚠️ 3.5.0 on 3.6.1 pushed (`293d96c`); 666 tests, strict 29 → 0; Ron: hand-test round 3.5.0; release notes: Ctrl+3 is now Laboratory, Ctrl+4 Exercise |
| 7 | Accounting+ | `AccountingPlus` | 3.4.4 | 147 | ⚠️ 3.5.0 on 3.6.1 pushed (`183b882`); 729 tests, strict 147 → 0 (the Exercise never repeats a problem shown as an Example); Ron: hand-test round 3.5.0; 2.0.0 status to check |
| 8 | MusicTheory+ | `MusicTheoryPlus` | 3.4.4 | 131 | ⚠️ 3.5.0 on 3.6.1 pushed (`7346b78`); strict 131 → 0 (the Exercise never repeats an example's problem); Neon splash (W.15, new); **to do (Claude): rerun the full App suite (stopped for low memory)**; Ron: hand-test round 3.5.0 (steps 1–9) |
| 9 | HumanAnatomy+ | `HumanAnatomyPlus` | 3.4.4 | 39 | ⚠️ 3.5.0 on 3.6.1 pushed (`037ad79`); 108 tests, strict 39 → 0; OpenStax A&P 2e licence corrected (32); Ron: hand-test round 3.5.0; release notes: Ctrl+3/4 swapped |
| 10 | CollegeCalculus+ | `CollegeCalculusPlus` | 3.4.4 | 239 | ⚠️ 3.5.0 on 3.6.1 pushed (`27afa9c`); strict 239 → 0; 93 OpenStax Calculus licences corrected; Neon splash (W.15); Ron: hand-test round 3.5.0, two new check questions (m8 q14, m16 q15); 2.0.0 live since 2026-12-15 |
| 11 | Physics+ | `PhysicsPlus` | 3.4.4 | 83 | ⚠️ 3.5.0 on 3.6.1 pushed (`c96f5b9`); Core 511, App classes pass one at a time, **to do (Claude): whole App suite once more (1 unnamed failure under memory pressure)**; strict 83 → **5** (five optional outcomes: Ron to decide, or a Learning Core gate exemption); 162 OpenStax licences corrected; Neon splash; Ron: hand-test round 3.5.0; 2.0.0 live |
| 12 | Circuits+ | `CircuitsPlus` | 3.4.4 | 46 | ⚠️ 3.5.0 on 3.6.1 pushed (`2adfc7c`); 181 tests, strict 46 → 0; Neon splash (W.15); Ron: hand-test round 3.5.0; decide: keep the 17 new Lab/optional check questions?; 2.0.0 live since 2026-12-15 |
| 13 | Instrumentation+ | `InstrumentationPlus` | 3.4.4 | 79 | ⚠️ 3.5.0 on 3.6.1 pushed (`a779cbf`); 223 tests, strict 79 → 0; Neon splash; **fixes a wrong key in live 2.0.0** (m6 q15: keyed from u_rep 0.0012, the budget says 0.0016: 0.0074 vs 0.0077 mm, checked by Claude); Ron: hand-test round 3.5.0, read 24 new check questions |
| 14 | Robotics+ | `RoboticsPlus` | 3.4.4 | 140 | ⚠️ 3.5.0 on 3.6.1 pushed (`aeb4c4d`); 527 tests, strict 140 → 0; Neon splash; Ron: hand-test round 3.5.0, keep the 37 Lab-outcome check questions?, subject check of m3 q13 vs 3.4 (tool length) and m4 q16; softwareplus.ai/robotics help names old Ctrl+3/4; 1.0.0 live |
| 15 | PythonProgramming+ | `PythonPlus` | 3.4.4 (Astra's merge) | 25 | ⚠️ 3.5.0 on 3.6.1 pushed (`9b100e4`); 44 tests (by class), strict 25 → 0; Neon splash; McKinney's online edition corrected (all rights reserved); Ron: hand-test round 3.5.0; 2.0.0 status to check |
| 16 | DataStructures+ | `DataStructuresPlus` | 3.4.4 (Astra's merge) | 23 | ⚠️ 3.5.0 on 3.6.1 pushed (`29f8654`); strict 23 → 0; Neon splash; **to do (Claude): full App test run and the hand-test copy (stopped for low memory)**; Ron: hand-test round 3.5.0; OpenDSA licence ambiguous (MIT vs "All rights reserved"); 2.0.0 never submitted |
| 17 | WebDevelopment+ | `WebDevelopmentPlus` | 3.4.4 (Astra's merge) | 76 | ⚠️ 3.5.0 on 3.6.1 pushed (`8451251`); App 49 + Browser 21 pass, strict 76 → 0; Neon splash; **to do (Claude): WebDev.Checking tests (stopped for low memory)**; Ron: hand-test round 3.5.0, REVIEW-LIST 26–28 (221 rebalanced questions, m14 q7 ADA Title II dates, javascript.info licence); softwareplus.ai/webdevelopment/help needs the new tabs and keys |
| 18 | GeneralChemistry+ | `GeneralChemistryPlus` | 3.4.4 (Astra's merge) | 224 | ⚠️ 3.5.0 on 3.6.1 pushed (`af453b5`); Notation 354 + Quantities 736 pass, strict 224 → 0 (Exercise guard for 11 small pools); 66 OpenStax Chemistry 2e licences corrected; Neon splash; **to do (Claude): whole App test project**; Ron: hand-test round 3.5.0; Part II add-on still pending |

Four books still have window tests that open on the desktop (Statistics+, CollegeAlgebra+, CollegeCalculus+,
GeneralChemistry+): move them off-screen before running tests.

## Submission schedule

Proposed when the books are ready (one a day).
