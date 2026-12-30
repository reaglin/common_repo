# CLAUDE.md — Ron Eaglin's app portfolio (routing)

Loaded for every session started in this folder **or any repo beneath it**. Its one job: **find the project, then the
file that says how to do the task.** Rules live in the files the table below names, not here.

1. Find the project in an index below.
2. Open **that repo's `CLAUDE.md`, then its `docs/DEVELOPMENT-PLAN.md`** (open questions, ⚠️ items, what is next).
3. Before acting, read the file for the kind of work you are doing:

| You are… | Read first |
|---|---|
| Changing or releasing **any program** (plan, dev cycle, UX review, About/feedback/update menus, versions) | `docs/PROGRAM-RULES.md` · `RELEASES.md` · `USABILITY-CHECKLIST.md` |
| Working on **any PlusBook** (window rules W.n, outcome maps, reviews, course guides, FCR listings) | `docs/PLUSBOOK-RULES.md` · `LearningCore\docs\PLUSBOOK-FEATURES.md` |
| Planning a **new PlusBook** (Phase 0: survey, guides, Parts, handoff) | `.agents\skills\plusbook-development\SKILL.md` (K–12: also `k12-state-standards`) |
| Taking a PlusBook **to the Store** | the `plusbook-release` skill (`.claude\skills\`) |
| Recording **reviewer feedback** on a PlusBook (collect, no changes yet) | `.agents\skills\plusbook-feedback\SKILL.md` · `docs/REVIEWER-FEEDBACK.md` |
| Auditing a PlusBook (QA, `REVIEW_NOTES.md`) | `.agents\skills\plusbook-audit\SKILL.md` · `REVIEW_NOTES_SUMMARY.md` |
| Moving a **college PlusBook to 3.5** | `docs/COLLEGE-35-PLAN.md` · `LearningCore\docs\OWN-WINDOW-3.5.md` (branch `phase-j-tab-flow`) |
| Working on a **High School PlusBook** | `docs/HS-PLUSBOOKS-PLAN.md` · `docs/K12-RELEASE-ROADMAP.md` · `docs/HS-PAID-PARTS-RELEASE-PLAN.md` |
| Changing **softwareplus.ai** (pages, privacy, feedback) | `SoftwarePlus\CLAUDE.md`; deploy rules in `docs/PROGRAM-RULES.md` |
| Building or releasing an **Android app** | `.claude\PLAYSTORE.md` · MAUI section of `docs/PROGRAM-RULES.md` |
| Writing or requesting **Florida course guides** | `CIATLE-REPO\Tools\CLAUDE.md` |
| **Connecting programs** to each other, or carrying out a handoff | `docs/INTEGRATION-PLAN.md` · `docs/handoffs/` |
| Changing a **shared library** | that repo's `CLAUDE.md` (users listed below) |

**Never, in any folder:** deploy the website except with `SoftwarePlus\deploy.ps1`; stage other sessions' files in a shared
repo (`git add <your paths>`, never `-A`); mark a plan item ✅ (only Ron verifies).

**Keep this file short (Ron, 2026-12-09; cut to routing 2026-12-17).** A repo's history, status and questions belong in that
repo's `CLAUDE.md` and plan; Store versions in `RELEASES.md`; per-program feature tables in `docs/PORTFOLIO-TRACKING.md`;
the rules in `docs/PROGRAM-RULES.md` and `docs/PLUSBOOK-RULES.md`. An index entry is a line: what it is, the repo, a short
"now". Before cutting more, ask Ron: he says what to keep. Old long version: `docs/CLAUDE-ARCHIVE-2026-12-09.md`.

## Current priorities (Ron, 2026-12-09; updated 2026-12-17)

1. **EducationFoundations+ is the next PlusBook in development** (Ron, 2026-12-17), on **Learning Core 3.6.x from branch
   `phase-j-tab-flow`**, using the shared **`PlusBookWindow`**. Parts I–III a go: Start here and Part I (1–15, 20) written, pilots 22 and 49;
   Parts IV–VI with Ron's reviewers. (ManufacturingFundamentals+ is published, Ron 2026-12-17.)
2. **ArtificialIntelligence+**: 3.1.0 in certification; Parts III–VI add-ons after go-live.
3. **The other audited PlusBooks**: address each one's `REVIEW_NOTES.md` and migrate it to the 3.x.x.x architecture.

**Every release on the new Learning Core (3.x) is numbered 3.x.x.x** (Ron, 2026-12-09).

## Index: Microsoft Store programs (WPF/.NET 10 unless noted)

| Repo | Product | What it is · now |
|---|---|---|
| `SMADA10\` | SMADA (→ Hydrology+ floated) | Stormwater hydrology package for Ron's textbook; free. 1.1.0 live |
| `AuthorPlus\` | Author+ | AI book-authoring tool (tree of sections/chapters, audiobook, video). 1.2.0 live |
| `Statistle\` | Statistics+ | PlusBook for EGN3443 statistics + Workbench calculator. 2.1.0 live; 2.2.0 prepared |
| `CourseConverterPlus\` | CourseConverter+ | Moves a course between LMS formats and to a website; replaces LMS-2-Website. Website output works; converting is next. Private repo since 2026-12-27 |
| `LMS-2-Website\` | LMS-2-Website | `.imscc` course export → static site on GitHub Pages. Not on the Store; being replaced by CourseConverter+ |
| `GamifyPlus\` | Gamify+ | Learning games as self-contained web pages; game types are data. 1.1.0 live; 1.2.0 packaged. Ron's Claude-made games are in `library\` |
| `EasyPeasyRetirement\` | Retirement+ | Retirement what-if planner, data local. Not yet on the Store |
| `TrafficLabPlus\` | TrafficLab+ | Real intersections (OpenStreetMap) → live traffic-simulation web page. 1.0.0 live |
| `VideoStoriesPlus\` | VideoStories+ | Spoken phone story → captioned short video (Whisper, ffmpeg). 1.0.0 live |
| `AccessibilityPlus\` | Accessibility+ | Accessibility checker/fixer for sites, files, `.imscc`. 1.1.0 live |
| `AlignmentPlus\` | Alignment+ | Course-quality and alignment suggestions; partner of Accessibility+. 1.1.0 live |
| `PreseMaker\` | CourseBuilder+ | Course builder (code name PreseMaker). 2.1.0 submitted |
| `CIATLE\` | Assessment+ | Program assessment (the CIATLE.FCE app). 2.0.0 live |
| `SeaGit\SEAGit\` | SEAGit | Store program (no plan file) |
| `BMPFast_2\` (here `BMPFast_V2\`) | BMPFast Plus | BMPFast v2: stormwater permitting, licenses sold at bmpfast.com. 2.0.7 live |
| `reaglin\BMPTrains` | BMPFast v1 | Commercial WinForms .NET 4.8 program, not on the Store |
| `TinnitusPlus\` | Tinnitus+ | Tinnitus tone experiment (WPF + NAudio, Core ready for MAUI). 1.0.0 prepared |
| `MySocialPlus\` | MySocial+ | Personal social-media reader, with My Events and My Things. **Not a Store program.** Phases 0–3 and 8 built; Ron's hand-tests 1–8 next |
| `MarkdownViewerPlus\` | MarkdownViewer+ | View-only Markdown viewer with Save As (HTML, PDF, HTML → Markdown); free. 1.0.0 submitted 2026-12-27, in certification |

## Index: PlusBooks (software textbooks on the Learning Core)

All on `LearningCore\`; each follows Florida course guides (floridacourserepo.com) and `docs/PLUSBOOK-RULES.md`.

| Repo | Product | Courses · now |
|---|---|---|
| `PLCPlus\` | PLC+ | PLC programming with simulated machines (Store ID 9NK6K23SSR27). 2.0.0 live; next 3.1.0.0, waits for the Resources tab (W.19) |
| `AppliedDatabasePlus\` | AppliedDatabase+ | COP4708/4709, SQLite inside. 1.2.0 live; 2.0.0 prepared |
| `PythonPlus\` | PythonProgramming+ | EGN3214, CPython inside (renamed from Python+ for the PSF). 1.0.0 live; 2.0.0 prepared |
| `DataStructuresPlus\` | DataStructures+ | COP3530 in Python/JavaScript. 1.0.0 live; 2.0.0 prepared |
| `WebDevelopmentPlus\` | WebDevelopment+ | COP4813/COP4834, WebView2. 1.0.0 live; 2.0.0 prepared |
| `CollegeAlgebraPlus\` | CollegeAlgebra+ | MAC1105 (+ Part I foundations). 2.0.0 live; 3.0.0 submitted 2026-12-10, in certification |
| `HumanAnatomyPlus\` | HumanAnatomy+ | BSC1085/1086. 1.0.0 live; 2.0.0 prepared (Part II add-on) |
| `GeneralChemistryPlus\` | GeneralChemistry+ | CHM2045/2046. 1.0.0 live; 2.0.0 prepared |
| `AccountingPlus\` | Accounting+ | ACG2021/2071. 1.0.0 live; 2.0.0 prepared (Part II add-on) |
| `MusicTheoryPlus\` | MusicTheory+ | MUT1111/1112, 1241/1242. 1.0.0 live; 2.0.0 prepared (Part II add-on) |
| `CollegeCalculusPlus\` | CollegeCalculus+ | MAC2311–2313, MAP2302. 2.0.0 prepared (first release) |
| `PhysicsPlus\` | Physics+ | PHY1053/1054, 2048/2049. 2.0.0 prepared (first release) |
| `CircuitsPlus\` | Circuits+ | EET1015/1021, EGN3373. 2.0.0 prepared (first release) |
| `InstrumentationPlus\` | Instrumentation+ | ETM1010C, ETS15xx. 2.0.0 prepared (first release) |
| `RoboticsPlus\` | Robotics+ | ETS1603C, ETS2604… 1.0.0 submitted 2026-12-03 |
| `ManufacturingFundamentalsPlus\` | ManufacturingFundamentals+ | ETI1701, ETD, ETI14xx, additive. 3.0.0 live (seen 2026-12-15); published (Ron, 2026-12-17) |
| `EngineeringQualityPlus\` | EngineeringQuality+ | ETI/EIN/ESI quality courses. Survey only; plan after Ron's guides |
| `ArtificialIntelligencePlus\` | ArtificialIntelligence+ | Florida `CAI` courses (6 Parts: I–II free, III–VI paid; Part VI industry case studies). 3.1.0 submitted 2026-12-12, in certification (Parts III–VI add-ons after go-live) |
| `EducationFoundationsPlus\` | EducationFoundations+ | Teacher-ed foundation courses (Morehead EDUC 100/EDF 207/EDF 211/EDSP 230 → EDF, DEP, EDP, EEX, EME, TSL). 3.6.0 submitted 2026-12-27, in certification (Parts III–VI locked). On Learning Core 3.6.14, shared `PlusBookWindow`. All six Parts written (Modules 0–120, finished 2026-12-22; Parts I–III a go, Ron 2026-12-17); Codex audit answered 2026-12-22 (`REVIEW_NOTES.md`); the score counts only module checks (Ron, 2026-12-22); Ron's test rounds 10–14 waiting; A+ icon, III–VI $14.99 add-ons; IV–VI with reviewers; **in active review** (2026-12-18): open questions public at softwareplus.ai/educationfoundations/review-questions/ |
| `CybersecurityPlus\` | Cybersecurity+ | Florida CTS/CET/CIS lower division + CIS/CNT/CET/CAP upper (Daytona A.T.C.), Linux/Windows/networking review. Phase 0 done 2026-12-22 (6 Parts, I, II, IV free, III, V, VI $14.99; simulated labs; not CompTIA-affiliated; reviewer Patrick Vilkinofsky); next Phase 1 on Learning Core 3.6.x (`phase-j-tab-flow`) |

**Not published yet, and the order to finish them:** `docs/UNPUBLISHED-PLAN.md` (2026-12-27), with EngineeringCore+ (new) and Physics+ → UniversityPhysics+.
**Upcoming, not started** (no repo yet): Mechatronics+, IndustrialAutomation+, Microcontrollers+, FluidMechanics+ (owns
hydraulics/pneumatics) — names reserved, all free, guide requests in `MANUFACTURING-GUIDE-REQUESTS.md` (allowlisted 2026-12-17; commit it from the machine that has it). Hydrology+ set aside.
## Index: High School PlusBooks (Learning Core 3.5)

`HSBiologyPlus`, `HSChemistryPlus`, `HSComputerSciencePlus`, `HSEarthSciencePlus`, `HSEconomicsPlus`, `HSEnglishPlus`,
`HSFineArtsPlus` (empty), `HSGovernmentPlus`, `HSHealthPlus`, `HSHistoryPlus`, `HSMathematicsPlus`,
`HSPersonalFinancePlus`, `HSPhysicsPlus`. Shared plan and status: `docs/HS-PLUSBOOKS-PLAN.md` (Claude, Codex and Gemini work
on them at once); versions in `RELEASES.md`.

## Index: Android / Google Play apps (.NET MAUI)

| Repo | ApplicationId | Notes |
|---|---|---|
| `Any6_FitnessTracker\` | `com.roneaglin.any6_fitnesstracker` | csproj nested: `Any6_FitnessTracker\Any6_FitnessTracker\` |
| `EasyPeasyGPX\` | `com.eaglin.easypeasygpx` | its `RELEASE.md` is the template for the others |
| `NaViViewer\` | `com.eaglin.naviviewer` | |
| `PunchMonkey\` | `com.eaglin.punchmonkey` (+ `.designer`) | two apps over one core; server is `PunchMonkeyServer\` |
| `AppOpenerAndTimer\` | `com.eaglin.appopenerandtimer` | in development, not yet on Play |
| `TinnitusPlus\` (`src/TinnitusPlus.Mobile`) | `com.eaglin.tinnitusplus` | 0.1 first build; Play steps are its plan 3.3 |

Other non-Store repos: `PunchMonkeyServer` (Blazor server, old privacy pages), `CIATLE*`, `ValidationCodeManager`,
`WindowsFormManager`, `reaglin`.

## Shared libraries (changing one affects its users)

- **`AiManager\`** — `Eaglin.AiManager`, the one AI layer for every AI program (providers, key store, usage, speech,
  pictures); NuGet packages in `C:\nuget-local` via `build\pack.ps1` (packages are built locally, not kept in git).
- **`LearningCore\`** — the one learning engine for every PlusBook (`Eaglin.Learning.*`: content, learners, reports,
  Python, Quantities, Mathematics, Circuits, Bench, Wpf window parts). Packed to `C:\nuget-local`. **Other sessions work in
  it at the same time: stage only your own files.** The PlusBook vision and features: its `docs/TEXTBOOK-VISION.md`,
  `PLUSBOOK-FEATURES.md`, `OUTCOME-MAP.md`, `PAID-PARTS.md`, `GROWING-A-PLUSBOOK.md`.
- **`CourseProject\`** — `Eaglin.CourseProject(.Windows)`, the course project shared by the **course family**
  (CourseBuilder+, Accessibility+, Alignment+); projects live in Documents because Store AppData is private.

**Latest Learning Core:** 3.6.x; `master` was brought up to `phase-j-tab-flow` (3.6.7, 2026-12-22), and work continues on
`phase-j-tab-flow`; check that repo's `CLAUDE.md` for which to build on.

## Other references in this folder

- `docs/RELEASE-PRIORITIES.md` — what goes to the Store next (one new PlusBook and two updates a day, by downloads): generated by
  `docs/release-priorities/build.py`; downloads and Ron's schedule in its `priorities.json`.
- `https://softwareplus.ai/status.html` (unlinked) — every program's version and site state.
- `docs/HS-IMAGE-PROMPTS.md` — images waiting for another AI · `maui_publish_to_google_play_guide.html`.
