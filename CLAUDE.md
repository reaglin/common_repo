# CLAUDE.md — Ron Eaglin's app portfolio (routing and shared rules)

Loaded for every session started in this folder **or any repo beneath it**. Its job is two things only:

1. **Send the work to the right folder**: the index below says what each repo is and where to start.
2. **Say what crosses folders**: shared libraries, the website, and the rules every program follows.

**Keep this file short (Ron, 2026-12-09).** A repo's history, status, versions, questions and hand-test rounds belong in
**that repo's `CLAUDE.md` and `docs/DEVELOPMENT-PLAN.md`**, and Store versions in `RELEASES.md`, never here. An entry
below is a line or two: what it is, the repo, and anything another folder must know. When a product's status changes,
change at most its short "now" note. Per-program feature tables live in `docs/PORTFOLIO-TRACKING.md`; the full file as it
was before this cut is `docs/CLAUDE-ARCHIVE-2026-12-09.md`.

**In any repo: start with its own `CLAUDE.md`, then its `docs/DEVELOPMENT-PLAN.md`.**

**When this file (or a repo's `CLAUDE.md`) approaches its limit, ask Ron before slimming it**: he has plans for where each
effort is going and will say what to keep (Ron, 2026-12-09).

## Current priorities (Ron, 2026-12-09)

1. **Complete and publish ManufacturingFundamentals+**: address its `REVIEW_NOTES.md`, check the program, Ron's
   manual-test, then prepare the release.
2. **ArtificialIntelligence+**: Phase 0 plan approved (2026-12-09), name reserved; ready for Claude Code Phases 1–9.
3. **The other audited PlusBooks**: address each one's `REVIEW_NOTES.md` and migrate it to the 3.x.x.x architecture.

**Every release on the new Learning Core (3.x) is numbered 3.x.x.x** (Ron, 2026-12-09).

## Index: Microsoft Store programs (WPF/.NET 10 unless noted)

| Repo | Product | What it is · now |
|---|---|---|
| `SMADA10\` | SMADA (→ Hydrology+ floated) | Stormwater hydrology package for Ron's textbook; free. 1.1.0 live |
| `AuthorPlus\` | Author+ | AI book-authoring tool (tree of sections/chapters, audiobook, video). 1.2.0 live |
| `Statistle\` | Statistics+ | PlusBook for EGN3443 statistics + Workbench calculator. 2.1.0 live; 2.2.0 prepared |
| `LMS-2-Website\` | LMS-2-Website | `.imscc` course export → static site on GitHub Pages. Not yet on the Store |
| `GamifyPlus\` | Gamify+ | Learning games as self-contained web pages; game types are data. 1.1.0 live |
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
| `MySocialPlus\` | MySocial+ | Personal social-media reader. **Not a Store program.** Plan stage |

## Index: PlusBooks (software textbooks on the Learning Core)

All on `LearningCore\`; each follows Florida course guides (floridacourserepo.com). Window rules W.1–W.17 below.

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
| `ManufacturingFundamentalsPlus\` | ManufacturingFundamentals+ | ETI1701, ETD, ETI14xx, additive. 3.0.0 submitted 2026-12-09, in certification |
| `EngineeringQualityPlus\` | EngineeringQuality+ | ETI/EIN/ESI quality courses. Survey only; plan after Ron's guides |
| `ArtificialIntelligencePlus\` | ArtificialIntelligence+ | Florida `CAI` courses (6 Parts: I–II free, III–VI paid; Part VI industry case studies). 3.1.0 submitted 2026-12-12, in certification (Parts III–VI add-ons after go-live) |
| `EducationFoundationsPlus\` | EducationFoundations+ | Teacher-ed foundation courses (Morehead EDUC 100/EDF 207/EDF 211/EDSP 230 → EDF, DEP, EDP, EEX, EME, TSL). Name reserved 2026-12-17; Phase 0: survey and guide requests in its `docs/sources/COURSE-SURVEY.md` |

**Upcoming, not started** (no repo yet): Mechatronics+, IndustrialAutomation+, Microcontrollers+, FluidMechanics+ (owns
hydraulics/pneumatics) — names reserved, all free, guide requests in `MANUFACTURING-GUIDE-REQUESTS.md`. Hydrology+ set aside.
**Cybersecurity+** queued (Ron, 2026-12-10): applied, Florida `CET`/`CTS` courses, Unix/Linux taught inside the book; first step
the guide survey and requests, `CYBERSECURITY-GUIDE-REQUESTS.md`.

## Index: Android / Google Play apps (.NET MAUI)

| Repo | ApplicationId | Notes |
|---|---|---|
| `Any6_FitnessTracker\` | `com.roneaglin.any6_fitnesstracker` | csproj nested: `Any6_FitnessTracker\Any6_FitnessTracker\` |
| `EasyPeasyGPX\` | `com.eaglin.easypeasygpx` | its `RELEASE.md` is the template for the others |
| `NaViViewer\` | `com.eaglin.naviviewer` | |
| `PunchMonkey\` | `com.eaglin.punchmonkey` (+ `.designer`) | two apps over one core; server is `PunchMonkeyServer\` |
| `AppOpenerAndTimer\` | `com.eaglin.appopenerandtimer` | in development, not yet on Play |
| `TinnitusPlus\` (`src/TinnitusPlus.Mobile`) | `com.eaglin.tinnitusplus` | 0.1 first build; Play steps are its plan 3.3 |

The Play tracker (versions, keystores, privacy URLs, release protocol): **`.claude\PLAYSTORE.md`** — read it for any Android work.

Other non-Store repos: `PunchMonkeyServer` (Blazor server, old privacy pages), `CIATLE*`, `ValidationCodeManager`,
`WindowsFormManager`, `reaglin`.

## Cross-folder: shared libraries (changing one affects its users)

- **`AiManager\`** — `Eaglin.AiManager`, the one AI layer for every AI program (providers, key store, usage, speech,
  pictures); NuGet packages in `C:\nuget-local` via `build\pack.ps1` (packages are built locally, not kept in git).
- **`LearningCore\`** — the one learning engine for every PlusBook (`Eaglin.Learning.*`: content, learners, reports,
  Python, Quantities, Mathematics, Circuits, Bench, Wpf window parts). Packed to `C:\nuget-local`. **Other sessions work in
  it at the same time: stage only your own files.** The PlusBook vision and features: its `docs/TEXTBOOK-VISION.md`,
  `PLUSBOOK-FEATURES.md`, `OUTCOME-MAP.md`, `PAID-PARTS.md`, `GROWING-A-PLUSBOOK.md`.
- **`CourseProject\`** — `Eaglin.CourseProject(.Windows)`, the course project shared by the **course family**
  (CourseBuilder+, Accessibility+, Alignment+); projects live in Documents because Store AppData is private.

## Cross-folder: the website SoftwarePlus.ai (`SoftwarePlus\`)

https://softwareplus.ai is the central home for help, privacy policies and pages of every program (static HTML, one
folder per program, Nginx on its own VPS). **Every Store release updates its program's page** (name, version, price, Store
link, features, screenshots, privacy); a release is not finished until the page matches.

- **Deploy only with `SoftwarePlus\deploy.ps1`**: check `.\deploy.ps1 -Status` first; publish only your own folder with
  `.\deploy.ps1 -Only <folder> -Reason "<program>: what changed"`; run it in the background and wait. **Never** copy to the
  server by hand, never stop another session's deploy; if one fails, read its log (`%LOCALAPPDATA%\SoftwarePlus\deploy\runs\`)
  and tell Ron before retrying.
- **Privacy policies** live at `softwareplus.ai/<program>/privacy/` (and `/projects/<app>/privacy/`); edit them there.
- Feedback form and inbox: `softwareplus.ai/feedback/` (`SoftwarePlus\docs\FEEDBACK-SETUP.md`).
- Other Projects (Android apps, websites) and Classes pages; details in `SoftwarePlus\CLAUDE.md`.

## Rules every program follows

Each rule's full wording, and the table of which program has it, is in `docs/PORTFOLIO-TRACKING.md`; update that table
when a program gains the feature.

- **Plan: `docs/DEVELOPMENT-PLAN.md` in every repo** (model: `LMS-2-Website`). Phases as tables `| # | Task | Done when |`,
  an "Open questions for Ron" section (dated), References at the end. Marks: none/⬜ to do; ⚠️ action needed from Ron (say
  what); ✅ verified **by Ron** — Claude never marks ✅. Update the plan in the same commit as the work. Repos without one get
  it when Ron next returns to them.
- **Development cycle:** (1) operational, with tests; (2) UI/UX — cognitive walkthrough + Nielsen heuristics via the
  `ux-reviewer` agent on every screen touched, fixes recorded (never assume the user knows the software; look at the
  running app for visuals); (3) human testing by Ron (`docs/MANUAL-TESTING.md`, a hand-test exe in `manual-test\`); (4)
  what testing returns becomes new plan items.
- **Usability checklist:** `USABILITY-CHECKLIST.md` (this folder) for every Store program; its end holds the manual-test template.
- **`RELEASES.md`** (this folder): every product's versions (Submitted, Approved, Status). Every session that prepares,
  submits or hears a version is live updates its row (and marks the previous Superseded), and updates
  `SoftwarePlus\site\apps.json` for a new program, rename, icon or summary, then `.\deploy.ps1 -Only apps.json`.
- **AI programs: the latest AI Manager with every release** (Ron, 2026-10-11): move the csproj to the latest
  `Eaglin.AiManager` (+ WPF/WinForms package), fix and test, then a hand-test exe in `manual-test\`. Plan items R.1, R.2.
- **The "+" names** (2026-09-26): a rename is a Store update on the same product; the package identity, code names,
  folders and save locations never change ("called X+ in front of a person, code name in the code"). The manifest
  DisplayName must match the reserved name. Every "+" icon is one white mark on the program's colour with a "+" in it.
- **Help ▸ About:** "Created by Dr. Ron Eaglin" with his picture (model: GamifyPlus); links to the program's
  softwareplus.ai page, its Microsoft Store page, and all programs (`https://softwareplus.ai/#programs`) (model:
  `AccessibilityPlus\...\AboutWindow.xaml`). New programs have all of it from 1.0; others add it with their next release.
- **Help ▸ Check for a new version…** via `Windows.Services.Store` (target `net10.0-windows10.0.19041.0`; model:
  `AccessibilityPlus\...\StoreUpdates.cs`).
- **Help ▸ Send feedback…** opens `https://softwareplus.ai/feedback/?program=<folder>&version=<x.y.z>` (PlusBooks add
  `&module=<m>.<i>`). At the start of each round, read the program's items marked Implement in the inbox and add them to its
  plan (F.2). **The release that adds it also adds "Feedback you send" to the program's privacy page** (F.3).
- **Announcement emails:** model `BMPFast_2\docs\release\announcement-mailchimp.html` (MailChimp code block, coloured
  sections, the links block as the main call to action).

## Rules every PlusBook follows

PlusBooks are free on the Store (some Parts are paid add-ons), accompany a real course taught by a professor, and use only
original content (CC BY-NC-SA sources are linked, never copied or given to the AI). The window requirements, each a row
W.n in every book's plan, added to published books with their next version and to new books from their first
(details in `LearningCore\docs\PLUSBOOK-FEATURES.md`):

- W.1–W.5 the window's room (parts that fold, PlusBook Tools row, path and help fold, colours per part); W.8 the path
  hides left; W.9 My notes and Ask the AI (optional) on separate tabs; W.10 feedback about a page; W.11 Fold the parts;
  **W.12 a Print tab**; **W.13 the outcomes mapped to the course guides** (`docs/OUTCOMES.md` and `outcome-map.json` from the
  book's outcomes script; model Circuits+ `tools/make_outcomes.py`; gaps are listed for the instructor, not treated as
  faults); W.13b where each outcome is met (book codes in `LearningCore\docs\OUTCOME-MAP.md`); **W.14 every screen fits
  1280 × 720** (model Instrumentation+'s `ScreenFit`); **W.15 a splash screen within 3 s** with the PlusBook logo candidate B
  (model Robotics+); W.16 a Feedback tab; W.17 the start-up fix into the Learning Core.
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

## Conventions shared by all the MAUI apps

- **Toolchain:** VS 2022 17.14 + `dotnet`; repos target **.NET 10 / `net10.0-android` (API 36)**. Builds need **JDK 17**:
  `-p:JavaSdkDirectory="C:\Program Files (x86)\Android\openjdk\jdk-17.0.14"`. Always build with `-f <tfm>-android`.
- **Upload keys** in `C:\keystores\` (Play App Signing on; these are upload keys); `aliases.txt` maps keystore → alias.
  Passwords never committed: gitignored `Directory.Build.props` (template in each repo). Verify with
  `keytool -printcert -jarfile <aab>` against the fingerprint in the app's `RELEASE.md` — Any6 and PunchMonkey have
  look-alike keystores that are *not* the registered key.
- **Release shape:** `RELEASE.md`, `store/` art + `release-notes-<ver>.txt`, signed AAB from
  `dotnet publish … -c Release -p:AndroidPackageFormat=aab`. Every upload needs a higher versionCode.
- **Device smoke test** before upload: release-signed APK via `adb install -r` (uninstall the Play copy first; never deploy
  Debug over a release-signed install — it wipes data). Test phone Samsung S24 Ultra; adb at
  `%LOCALAPPDATA%\Android\Sdk\platform-tools\adb.exe`; phone must be unlocked.
- **Code style:** CommunityToolkit.Mvvm, pages from DI, `x:DataType` bindings, `AppThemeBinding`; MAUI 10
  `DisplayAlertAsync`. A Play-policy fix in one repo: say whether the others need it and update `.claude\PLAYSTORE.md`.

## Useful references in this folder

- `RELEASES.md` — every product's versions and status.
- `docs/PORTFOLIO-TRACKING.md` — per-program tables: AI Manager pins, reserved names, About links, Check for a new
  version, Send feedback, W.13.
- `docs/CLAUDE-ARCHIVE-2026-12-09.md` — the old long version of this file (history; not maintained).
- `.claude\PLAYSTORE.md` — the Play Store tracker.
- `USABILITY-CHECKLIST.md`, `MANUFACTURING-GUIDE-REQUESTS.md`, `maui_publish_to_google_play_guide.html`.
- `https://softwareplus.ai/status.html` (unlinked) — every program's version and site state.
