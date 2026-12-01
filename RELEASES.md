# Releases — every product, every version

One table per store. **Submitted** = sent for certification (Microsoft) or uploaded to a track (Google Play).
**Approved** = live on the store. **Status** = has the product changed since that submission?

| Status | Means |
|---|---|
| Superseded | an older version; a later one was submitted |
| In certification | submitted, not live yet |
| Live — no changes | the newest live version; nothing committed since it was submitted |
| Live — changed since | the newest live version; work committed since (commits, last date) — the next version has material |
| Prepared, not submitted | a package or version is built and waits for Ron |

— means the date was not recorded. Status checked **2026-11-20** (commits since each submission, `git log`).
Sessions keep this file current (rule in `CLAUDE.md`, "Every Store submission: RELEASES.md").

## Microsoft Store

| Product (repo) | Version | Submitted | Approved | Status |
|---|---|---|---|---|
| **CourseBuilder+** (`PreseMaker`) | 1.x as PreseMaker | — | — | Superseded |
| | 2.0.0 | — | 2026-09-29 | Superseded |
| | 2.0.1 | — | 2026-10-05 | Superseded |
| | 2.0.2 | 2026-10-14 | ~2026-10-15 | Superseded |
| | 2.0.3 | 2026-11-16 | 2026-11-18 | Superseded |
| | 2.0.4 | 2026-11-20 | 2026-11-21 | Live — changed since (to 2026-11-22: 2.1.0 submitted) |
| | 2.1.0 | 2026-11-22 | | In certification (the course family, Send feedback) |
| **Assessment+** (`CIATLE`) | 1.4.0 (CIATLE-FCE) | 2026-09-21 | — | Superseded |
| | 1.5.0 | 2026-09-22 | — | Superseded |
| | 1.6.0 | 2026-09-23 | — | Superseded |
| | 2.0.0 | 2026-10-01 | 2026-10-01 | Live — changed since (11 commits, to 2026-10-31) |
| **Gamify+** (`GamifyPlus`) | 1.0.0 | 2026-09-24 | — | Superseded |
| | 1.1.0 | 2026-09-25 | 2026-09-26 | Live — changed since (20 commits, to 2026-11-02) |
| | 1.2.0 | | | Prepared, not submitted |
| **Author+** (`AuthorPlus`) | 1.0.0 | 2026-11-05 | 2026-11-06 | Superseded |
| | 1.1.0 | — | 2026-11-06 | Superseded |
| | 1.2.0 | — | 2026-11-09 | Live — no changes |
| **Statistle → Statistics+** (`Statistle`) | 1.x | — | — | Superseded |
| | 2.0.0 | | | ❌ uploaded to draft Submission 2 (2026-11-12), never submitted; superseded by 2.1.0 |
| | 2.1.0 | 2026-11-23 | 2026-11-24 | Live — changed since (tagged `v2.1.0`; the first Statistics+ release: the PlusBooks' window, Parts I and III written, Part II in development, Send feedback; WACK PASS 23/24; since: the readiness round and Module 15, 2026-12-01, all in 2.2.0) |
| | 2.2.0 | | | Prepared, not submitted (2026-12-01): `Statsitle\artifacts\Statistle_2.2.0.0_x64_bundle.msixupload` (78.3 MB; identity `DeanEaglin.statistle` 2.2.0.0, family name checked); W.8–W.14 (the window's room, the Print tab, the course tables for EGN3443, STA2023 and STA3032, 1280 × 720); Part II's Module 15 Advanced Regression and Experimental Design with Nonlinear regression and Two-level factorial design in the Workbench (16–18 in development); Learning Core 1.40.1; **free, no add-ons**; 816 tests; ten new screenshots; softwareplus.ai/statistle deployed. Ron: WACK and upload; then Claude the rest of the update in Partner Center |
| **SEAGit** (`SeaGit\SEAGit`) | 1.0.5 | — | — | Live — changed since (to 2026-10-31) |
| | 1.0.6 | | | Prepared, not submitted |
| **SMADA** (`SMADA10`) | 1.0.0 | 2026-09-09 | 2026-10-13 | Superseded |
| | 1.1.0 | 2026-10-14 | 2026-10-15 | Live — changed since (63 commits, to 2026-10-31) |
| **TrafficLab+** (`TrafficLabPlus`) | 1.0.0 | 2026-10-10 | 2026-10-10 | Live — changed since (7 commits, to 2026-10-31); 1.1 in development |
| **VideoStories+** (`VideoStoriesPlus`) | 1.0.0 | 2026-10-13 | 2026-10-14 | Live — changed since (5 commits, to 2026-10-31) |
| **Accessibility+** (`AccessibilityPlus`) | 1.0.0 | 2026-10-29 | 2026-10-30 | Superseded |
| | 1.0.1 | — | 2026-10-31 | Superseded |
| | 1.0.2 | — | 2026-11-05 | Superseded |
| | 1.1.0 | 2026-11-22 | 2026-11-22 | Live — no changes |
| **Alignment+** (`AlignmentPlus`) | 1.0.0 | 2026-11-21 | 2026-11-22 | Superseded |
| | 1.1.0 | 2026-11-22 | 2026-11-22 | Live — no changes |
| **BMPFast Plus** (`BMPFast_2`) | 2.0.3 | 2026-10-29 | — | Superseded |
| | 2.0.4 | 2026-11-02 | by 2026-11-12 | Superseded |
| | 2.0.5 | 2026-11-12 | 2026-11-20 | Superseded |
| | 2.0.6 | 2026-11-20 | by 2026-11-30 | Superseded |
| | 2.0.7 | 2026-11-30 | 2026-12-01 | Live — no changes (Help ▸ Features and the features page, Help ▸ Send feedback; no calculation changes) |
| **AppliedDatabase+** (`AppliedDatabasePlus`) | 1.0.0 | — | 2026-11-19 | Superseded |
| | 1.1.0 | — | 2026-11-19 | Superseded |
| | 1.2.0 | 2026-11-24 | 2026-12-01 | Live — changed since (Part II, the Python and Document labs; tagged `v1.2.0`; since: the readiness round and 2.0.0, 2026-12-01) |
| | 2.0.0 | | | Prepared, not submitted (2026-12-01: `AppliedDatabasePlus\artifacts\store\AppliedDatabasePlus_2.0.0.0_x64_bundle.msixupload`, 95.6 MB; the planned 1.3.0; Learning Core 1.40.1, AI Manager 1.9.0; Hide menu, Fold the parts, Ask the AI tab, feedback about a page, the Print tab, the courses each module meets (COP4708, COP4709, COP2700, COP4710, CTS2433, CTS2445, COP3703, CGS1540), 1280 × 720; free in full, no add-ons; ten new screenshots. Ron: WACK and upload; then Claude the rest of the submission) |
| **DataStructures+** (`DataStructuresPlus`) | 1.0.0 | 2026-11-19 | 2026-12-01 | Live — changed since (tagged `v1.0.0`; submitted as direct link only, now listed on softwareplus.ai; approved date from Ron's report of 2026-12-01; since: the structure playground, a free Tool, to 2026-11-29; 1.1.0's readiness round 2026-12-01: Learning Core 1.40.1, the PlusBooks' window W.1–W.14, Send feedback, Print, the outcome map; no package yet) |
| | 2.0.0 | | | Prepared, not submitted (2026-12-01; the planned 1.1.0 renumbered for the core changes: Learning Core 1.40.1, the PlusBooks' window W.1–W.14, Send feedback, Print in the learner's language, the outcome tables with COP3530 and six more guides, the playground on the Tools row; whole book free, no add-ons; C, sorting bars in Examples and the Big O lab in development); `DataStructuresPlus\artifacts\store\DataStructuresPlus_2.0.0.0_x64_bundle.msixupload` (190.6 MB); Ron: WACK, upload (visibility his choice: 1.0.0 went out direct link only); then the submission |
| **HumanAnatomy+** (`HumanAnatomyPlus`) | 1.0.0 | 2026-11-25 | by 2026-11-27 | Live — changed since (2.0.0 prepared 2026-12-01) (Start here and Part I, Modules 1–18; the new window W.8–W.10; public, discoverable, free, 3+; tagged `v1.0.0`; its softwareplus.ai page, home tile and `apps.json` 2026-11-27) |
| **HumanAnatomy+** (`HumanAnatomyPlus`), 9P18W6QBG8R1 | 1.1.0 | | | Superseded by 2.0.0 (never submitted: built 2026-11-26/27 with add-on 9NQ2P0CBFJVC, Submission 2 filled in 2026-11-27, Submit held for the tax and payout review; on 2026-12-01 the version became 2.0.0 for the core changes) |
| **HumanAnatomy+** (`HumanAnatomyPlus`), 9P18W6QBG8R1 | 2.0.0 | 2026-12-01 | | In certification (submitted 2026-12-01 by Claude in Partner Center, Ron approving: Submission 2 with the 2.0.0.0 `.msixbundle` only, WACK PASS 23/24, the 2.0 description, short description, What's new and 20 features, the ten screenshots redrawn from the 2.0.0 build with their README captions, the testers' notes with the free tools, IARC 3+ with In-App Purchases; **add-on 9NQ2P0CBFJVC submitted the same day**, $14.99). Prepared 2026-12-01: `HumanAnatomyPlus\artifacts\store\HumanAnatomyPlus_2.0.0.0_x64_bundle.msixupload`; Learning Core 1.40.1; Part II · The Body's Systems at Work sold as the $14.99 add-on 9NQ2P0CBFJVC, submitted with the update; the free tools (the Atlas by body system, the 3D body, My flashcards, Wikipedia links); Fold the parts, the Print tab, the courses each module's outcomes meet, every screen at 1280 × 720; the fetal circulation, a differential count, auscultation, urine sediment and the fetal pig pages; ten new screenshots; Partner Center's Submission 2 to be updated with the package and the 2.0 listing. Ron: WACK and upload; then Claude the rest of the submission and the add-on) |
| **MusicTheory+** (`MusicTheoryPlus`), 9P7CFSCB51T4 | 1.0.0 | 2026-11-26 | 2026-11-26 | Live — changed since (2.0.0 prepared 2026-12-01; tagged `v1.0.0`; Start here and Part I, Modules 1–11, free; since: Part II · Harmony in Motion written as a $14.99 add-on, the next version) |
| **MusicTheory+** (`MusicTheoryPlus`), 9P7CFSCB51T4 | 1.1.0 | | | Superseded by 2.0.0 (2026-12-01), **never submitted**: its 2026-11-27 package must not be uploaded (it predates the free tools, the microphone and the 2.0 core). Partner Center's Submission 2, filled in for it 2026-11-27 (listing, screenshots, seven search terms, IARC with In-App Purchases, testers' notes), is updated for 2.0.0. Add-on 9P3K73D129NC created 2026-11-27 |
| **MusicTheory+** (`MusicTheoryPlus`), 9P7CFSCB51T4 | 2.0.0 | 2026-12-01 | | In certification (submitted 2026-12-01 by Claude in Partner Center, Ron approving: Submission 2 with the 2.0.0.0 package only, WACK PASS 23/24, the 2.0 description, What's new and 20 features, the ten screenshots redrawn from the 2.0.0 build, the testers' notes with the microphone, IARC 3+ with In-App Purchases; **add-on 9P3K73D129NC submitted the same day**, $14.99). `MusicTheoryPlus\artifacts\store\MusicTheoryPlus_2.0.0.0_x64_bundle.msixupload` (70.3 MB; family name checked). Part II · Harmony in Motion sold through the $14.99 add-on 9P3K73D129NC; the four free tools (the package declares the microphone for the Tuner); W.8–W.14 (the window's room, Print, the course tables for MUT1111/1241 and MUT1112/1242, 1280 × 720); Learning Core 1.40.1. Ron: WACK and the upload into Submission 2; then Claude the rest of Submission 2, Submit, and the add-on's submission |
| **Accounting+** (`AccountingPlus`), 9NX2R1K3GDM2 | 1.0.0 | 2026-11-27 | 2026-12-01 | Live — changed since (2.0.0 prepared 2026-12-01; tagged `v1.0.0`; approved date from Ron's report of 2026-12-01; since: four free tools, the W.13 outcome map, Learning Core 1.40.1, the Print tab (W.12), every screen at 1280 × 720 (W.14); the planned 1.1.0 became 2.0.0, never packaged) (submitted 2026-11-27 by Claude in Chrome after Ron's WACK pass and upload; IARC 3+ / Everyone with In-App Purchases, accepted by Ron); add-on 9N4B3BJDM4XT ready, submitted once the app is live (2026-11-26: the whole book — Start here and Part I · Financial Accounting, Modules 1–15, free; Part II · Managerial Accounting, Modules 16–30 with the third practice set and the case, a $14.99 durable add-on; public and discoverable; icon A; softwareplus.ai/accounting with Purchases in its privacy policy). Ron: round 11, WACK on the new `.msixupload`, submit the app; then the add-on |
| **Accounting+** (`AccountingPlus`), 9NX2R1K3GDM2 | 2.0.0 | | | Prepared, not submitted (2026-12-01): `AccountingPlus\artifacts\store\AccountingPlus_2.0.0.0_x64_bundle.msixupload` (69.6 MB; family name checked). Learning Core 1.40.1; the four free tools, Print, the outcome tables by Part, 1280 × 720. **Part II · Managerial Accounting sold** (add-on 9N4B3BJDM4XT, $14.99 durable, in the manifest; created 2026-11-27, never submitted: it goes in for certification with this update). Ron: WACK and upload; then Claude the rest of the submission and the add-on |
| **PLC+** (`PLCPlus`) | 1.0.0 | — | by 2026-11-17 (hidden; public since 2026-11-18) | Superseded |
| | 1.0.1 | | | ❌ never submitted; superseded by 1.1.0 |
| | 1.1.0 | 2026-11-23 | 2026-11-24 | Live — changed since (tagged `v1.1.0`; the PlusBooks' window, Send feedback, 1.0.1's features; WACK PASS 23/24; since: the readiness round and Modules 9, 10 and 12, 2026-12-01, all in 2.0.0) |
| | 1.2.0 | | | ❌ never packaged; became 2.0.0 (2026-12-01, the core changes) |
| | 2.0.0 | | | Prepared, not submitted (2026-12-01): `PLCPlus\artifacts\store\PLCPlus_2.0.0.0_x64_bundle.msixupload` (69.6 MB; identity `DeanEaglin.PLC` 2.0.0.0, family name checked); all twelve modules (9 analog and PID, 10 Structured Text, 12 industrial systems, written 2026-12-01); the five free Tools; W.8–W.14 (the window's room, Print, the course tables for ETS1542C, ETS1542, ETS2542C, ETS2544C, ETS1540, 1280 × 720); Learning Core 1.40.1, AI Manager 1.9.0; **free, no add-ons**; ten new screenshots. Ron: WACK and upload; then Claude the rest of the update in Partner Center |
| **Tinnitus+** (`TinnitusPlus`) | 1.0.0 | | | Prepared, not submitted |
| **PythonProgramming+** (`PythonPlus`), a new product, 9NNW39ZSGGGN (reserved 2026-11-23 at the PSF's request; plan phase 13) | 1.0.0 |  2026-11-23 | 2026-11-24 | Live — changed since (2.0.0 prepared 2026-12-01; tagged `v1.0.0`) |
| **PythonProgramming+** (`PythonPlus`), 9NNW39ZSGGGN | 1.1.0 | | | Superseded by 2.0.0 (never built; on 2026-12-01 the planned 1.1.0 became 2.0.0 for the core changes) |
| **PythonProgramming+** (`PythonPlus`), 9NNW39ZSGGGN | 2.0.0 | | | Prepared, not submitted (2026-12-01: `PythonPlus\artifacts\store\PythonPlus_2.0.0.0_x64_bundle.msixupload`, 189.0 MB with the Python runtime; family name checked; Learning Core 1.40.1, AI Manager 1.9.0; Part II · Advanced Python Topics (Modules 11–15) in the book, Part III in development; the Python scratchpad (a free tool); W.7–W.14 (the window's room, Print, the course tables for EGN3214, COP1000, COP2034, COP2047, COP1047C, 1280 × 720); **free, no add-ons**; the PSF trademark notice kept; new screenshots. Ron: WACK and upload; then Claude the rest of the update in Partner Center) |
| Python+ (`PythonPlus`), 9PGZ83LZ3HD1: replaced by PythonProgramming+ | 1.0.0 | 2026-11-22 | | Withdrawn from certification 2026-11-23 (never published); the product deleted by Ron 2026-11-23 |
| **LMS-2-Website** | 1.0.0 | | | In development (phase 5 is the Store) |
| **Retirement+** (`EasyPeasyRetirement`) | 1.0.0 | | | In development |
| **WebDevelopment+** (`WebDevelopmentPlus`), 9NSV6R442B0M | 1.0.0 | 2026-11-23 | 2026-12-01 | Live — changed since (public, discoverable, free; the whole book; tagged `v1.0.0`; approved date from Ron's report of 2026-12-01; since: the readiness round and 2.0.0, 2026-12-01) |
| | 2.0.0 | | | Prepared, not submitted (2026-12-01: `WebDevelopmentPlus\artifacts\store\WebDevelopmentPlus_2.0.0.0_x64_bundle.msixupload`, 84.1 MB, read back: `DeanEaglin.WebDevelopment` 2.0.0.0; the planned 1.1.0; Learning Core 1.40.1, AI Manager 1.9.0; Hide menu, Fold the parts, Ask the AI tab, feedback about a page, the Print tab, the course tables (COP4813, COP4834), 1280 × 720, 21.3's Example no longer its Exercise's answer; free in full, no add-ons; ⚠️ Ron: WACK and upload) |
| **GeneralChemistry+** (`GeneralChemistryPlus`), 9NL69VCNG1G1 | 1.0.0 | 2026-11-25 | 2026-11-26 | Live — changed since (tagged `v1.0.0`; Start here and all of Part I, Modules 1–12, free, public; since: Part II's heading says $14.99 from the Store later) |
| **GeneralChemistry+** (`GeneralChemistryPlus`), 9NL69VCNG1G1 | 1.1.0 | | | Superseded by 2.0.0 (never submitted; prepared 2026-11-27, waited for the add-on's Store ID) |
| **GeneralChemistry+** (`GeneralChemistryPlus`), 9NL69VCNG1G1 | 2.0.0 | | | Prepared, not submitted (2026-12-01: `GeneralChemistryPlus\artifacts\store\GeneralChemistryPlus_2.0.0.0_x64_bundle.msixupload`, 71.4 MB; Learning Core 1.40.1, the PlusBook core changes (Print tab, outcome tables, 1280 × 720, the window's room), the periodic table and nine calculators; Part II held back as in development while its add-on is not created; listing and ten screenshots in `docs/release/STORE-SUBMISSION.md`; Ron: WACK and upload, then Claude the rest; after live the Part II add-on and 2.0.1) |
| **CollegeAlgebra+** (`CollegeAlgebraPlus`), 9N9PJMBVZ42L | 1.0.0 | 2026-11-25 | | In certification (both Parts, Modules 1–27, the placement check; marked "still in testing" in the program and the listing; free; public; live status unconfirmed — 2.0.0 prepared 2026-12-01 supersedes it either way) |
| **CollegeAlgebra+** (`CollegeAlgebraPlus`), 9N9PJMBVZ42L | 1.1.0 | | | Superseded by 2.0.0 (never submitted or packaged for the Store: Part II as a $14.99 add-on, built 2026-11-26, waited for the add-on's Store ID) |
| **CollegeAlgebra+** (`CollegeAlgebraPlus`), 9N9PJMBVZ42L | 2.0.0 | | | Prepared, not submitted (2026-12-01: `CollegeAlgebraPlus\artifacts\store\CollegeAlgebraPlus_2.0.0.0_x64_bundle.msixupload`, 76.3 MB, family name checked; Learning Core 1.40.1; **both Parts still free, as 1.0.0** — no add-on exists yet, and a placeholder would have locked Part II for 1.0.0's learners, so the paid Part II is a 2.0.x (plan 13.6, Ron to agree); the free tools (equation solver, matrix calculator, grapher); Fold the parts, the Print tab, the courses each module meets (MAC1105, MAT1033, MAT0018/0028/0022), every screen at 1280 × 720. Ron: WACK and upload; then Claude the rest of the submission; then the add-on and the 2.0.x) |
| **CollegeCalculus+** (`CollegeCalculusPlus`), 9PFTFHW26HSX | 2.0.0 | 2026-12-01 | | In certification (the first submission, 2026-12-01, filled in by Claude in Partner Center and submitted on Ron's OK with icon A: free, public, discoverable; IARC 3+ / Everyone; nine screenshots with captions; WACK PASS 23/24; search keywords not entered). Prepared 2026-12-01, the first release: `CollegeCalculusPlus\artifacts\store\CollegeCalculusPlus_2.0.0.0_x64_bundle.msixupload`, 73.9 MB, family name `DeanEaglin.CollegeCalculus_xs303fgqvwdg8` checked; Learning Core 1.40.1; Start here and Part I free; Parts II–IV held back as *in development* while their add-on IDs are placeholders; icon A until Ron chooses. Ron: WACK and upload; then Claude the rest of the submission; then the add-ons Parts II, III, IV at $14.99 and a 2.0.1) |
| **Physics+** (`PhysicsPlus`), 9P5W6WSV0PBG | 2.0.0 | | | Prepared, not submitted (2026-12-01; the first release, numbered 2.0.0 for the core changes — its 1.0.0 was never submitted): Start here, Part I and Part III free with their labs on the lab bench, My lab data, Your course, eight free Tools, Print and the outcome tables on Learning Core 1.40.1; Parts II and IV held back (placeholder add-on IDs), Part V unlisted; `PhysicsPlus\artifacts\store\PhysicsPlus_2.0.0.0_x64_bundle.msixupload` (80.9 MB); Ron: WACK, upload; then the submission; add-ons Part II and Part IV ($14.99) after it is live
| **Circuits+** (`CircuitsPlus`), 9P586RKRC9TC | 2.0.0 | 2026-12-01 | | In certification (the first submission, 2026-12-01, filled in by Claude in Partner Center and submitted on Ron's OK: free, public, discoverable; IARC 3+ / Everyone; nine screenshots with captions; WACK PASS 23/24; search keywords not entered, the box refused them). Prepared 2026-12-01; the first release, numbered 2.0.0 for the core changes — never published, 0.1.0 before): Start here and Part I · DC Circuits written and free, the circuit bench, Your course, four free Tools, Print and the outcome tables on Learning Core 1.40.1; Part II · AC Circuits free and in development; Part III held back (placeholder add-on ID); `CircuitsPlus\artifacts\store\CircuitsPlus_2.0.0.0_x64_bundle.msixupload` (72.2 MB); Ron: WACK, upload; then the submission; add-on Part III ($14.99) after it is live |
| **Instrumentation+** (`InstrumentationPlus`), 9P3KRN41SP7V | 2.0.0 | | | Prepared, not submitted (2026-12-01; the first release, numbered 2.0.0 for the core changes — never published, 0.1.0 before): Start here and Part I · Metrology and Measurement (Modules 1–20) written, the drawn instruments with each misreading named, Show my work, My lab data, Your course, three free Tools, Print and the outcome tables on Learning Core 1.40.1, AI Manager 1.9.0; Parts II and III free and in development; **free in full, no add-ons**; icon A; ten screenshots; `InstrumentationPlus\artifacts\store\InstrumentationPlus_2.0.0.0_x64_bundle.msixupload` (71.8 MB), family name checked; Ron: WACK, upload; then Claude the rest of the submission |

## Google Play

As recorded in `.claude\PLAYSTORE.md` (last updated there 2026-08-29); confirm in Play Console.

| Product (repo) | Version (code) | Submitted | Approved | Status |
|---|---|---|---|---|
| **EasyPeasyGPX** | 1.0 (2) | 2026-08-17 | — | Superseded |
| | 1.0 (3) | 2026-08-22 | — | Live? — no changes since 2026-09-17 |
| **NaViViewer** | 1.0 (6) | 2026-08-17 | rollout in progress 2026-08-22 | Live — changed since (5 commits, to 2026-09-17) |
| **PunchMonkey** | 1.22 (22) | — | in Production 2026-08-18 | Live — changed since (to 2026-09-17) |
| | 1.22 (23) / (24) | | | Prepared, not submitted |
| **Any6 Fitness Tracker** (`Any6_FitnessTracker`) | 1.1 (5) | | | Prepared, waiting for production access |
