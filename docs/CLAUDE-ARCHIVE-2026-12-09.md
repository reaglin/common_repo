# repos\CLAUDE.md as it was on 2026-12-09 (archive)

The root CLAUDE.md was cut to a routing index on 2026-12-09 (Ron: the root file is for sending a prompt to the right folder and for what affects other folders). This is the whole file before that cut, word for word, so nothing was lost. A session working in a repo can look here for any status line its own `CLAUDE.md` lacks and move it there. Not loaded automatically; do not add to it.

---

# CLAUDE.md — Ron Eaglin's app portfolio (shared guidance)

This file is loaded for any session started in `C:\Users\ronal\source\repos\` **or any repo
beneath it** (Claude Code reads CLAUDE.md from every parent directory). Each app repo has its
own `CLAUDE.md` with project specifics; this one carries what is common across them.
Start a session here when the work spans more than one app.

## Android / Google Play apps (.NET MAUI)

| Repo | ApplicationId | Play status | Notes |
|---|---|---|---|
| `Any6_FitnessTracker\` | `com.roneaglin.any6_fitnesstracker` | closed testing done; production access requested 2026-08-19 | csproj is nested: `Any6_FitnessTracker\Any6_FitnessTracker\` |
| `EasyPeasyGPX\` | `com.eaglin.easypeasygpx` | 1.0 (3) API-36 build uploaded to Production 2026-08-22 | its `RELEASE.md` is the template for the others |
| `NaViViewer\` | `com.eaglin.naviviewer` | 1.0 (6) submitted to Production | |
| `PunchMonkey\` | `com.eaglin.punchmonkey` (+ `.designer`) | 1.22 (22) built, upload pending | two apps over one core; server is `PunchMonkeyServer\` |
| `AppOpenerAndTimer\` | `com.eaglin.appopenerandtimer` | in development (net9.0, not yet on Play) | |
| `TinnitusPlus\` (`src/TinnitusPlus.Mobile`) | `com.eaglin.tinnitusplus` | 0.1 (1) first build 2026-12-08: sound check only (plan 3.1a), not yet on Play | the Windows Tinnitus+ on the same Core; Play steps are its plan 3.3 |

Non-Play repos here: `PunchMonkeyServer` (Blazor server + privacy-policy pages for all apps),
`CIATLE*`, `PreseMaker`, `SeaGit`, `ValidationCodeManager`, `WindowsFormManager`, `reaglin`.

## Desktop / Microsoft Store

- **`SMADA10\`** — SMADA (Stormwater Management and Design Aid), a WPF/.NET 10 rebuild of the
  hydrology package that accompanies *Hydrology: Water Quantity and Quality Control*. Free
  software, intended for the Microsoft Store, supporting Ron's paid products. Phases 0-5 of
  `docs/DEVELOPMENT-PLAN.md` are complete as of 2026-09-03. On the Microsoft Store
  (https://apps.microsoft.com/detail/9nntz8389wtk): 1.0.0 live 2026-10-13 (tag `v1.0.0`), **1.1.0 live
  2026-10-15** (tag `v1.1.0`; Weir calculator, Regression rebuilt, Flow/Statistics drop-downs;
  privacy now `https://softwareplus.ai/smada/privacy/`).
  **Start with that repo's `CLAUDE.md` and `docs/DEVELOPMENT-PLAN.md`.** Hand-test build lives
  in `SMADA10\manual-test\SMADA.exe` (see its `docs/MANUAL-TESTING.md`).
  Shares an approach with `reaglin\BMPTrains` — property metadata via an attribute.
- **`AuthorPlus\`** — AI-enhanced book-authoring tool (chapters in a rich-text editor, characters,
  timeline, plotlines in one tree). WPF/.NET 10, Microsoft Store app — free at 1.0 (Ron, 2026-11-05); repo
  `github.com/reaglin/AuthorPlus`. Scaffolded 2026-09-04 (phase 0 of `docs/DEVELOPMENT-PLAN.md`).
  Book = folder of files under `Documents\AuthorPlus\Books`. **Re-planned 2026-09-12:** tree is
  Book → Sections → Chapters → Items (CIATLE Program Assessment style); Ron's own trilogy
  (*The Book of One*, three parts of DOCX chapters) is the live test case
  (`docs/TRILOGY-TEST-CASE.md`); AI goes through the shared `AiManager` package below, replacing
  its copied `AuthorPlus.AI`. **1.0.0 prepared for the Store 2026-11-05**: identity `DeanEaglin.Author`, Store ID
  9MZCBQVSSDVG (https://apps.microsoft.com/detail/9MZCBQVSSDVG); new **File › Export Project / Import Project** (the whole
  book with its versions as one `.authorplus` file, to work on another computer and back); AI Manager 1.7.0; Check for a new
  version; the program says Author+; the icon with the title under the page (Ron chose B); **free**; WACK PASS 23/24;
  Ron's hand-tests passed; submitted for certification 2026-11-05; **1.0.0 live on the Microsoft Store 2026-11-06** (tagged `v1.0.0`; its
  softwareplus.ai page and home tile link to the Store). **1.1.0 live on the Microsoft Store 2026-11-06** (tagged `v1.1.0`; its softwareplus.ai page has the modes, voices, audiobook and *The Keeper of Gull Point* as an example; editor modes Write/Create/Analysis/Characters/Plotlines/Listen, Google voices, audiobook export with M4B, pronunciations; AI Manager 1.9.0; WACK PASS 23/24; privacy policy updated for Google Cloud Text-to-Speech). **1.2.0 live on the Microsoft Store 2026-11-09** (tagged `v1.2.0`; a video for YouTube from a chapter or the whole book, made from the audiobook tracks with Media Foundation; Generated Audio/Video, one page in the tree of everything made from the book; its softwareplus.ai page plays chapter 1 of *The Keeper of Gull Point* as a video; WACK PASS 23/24). **Start with its `CLAUDE.md`.**
- **`Statistle\`** — statistics calculation and learning app following Ron's EGN3443 course
  (`github.com/reaglin/egn3443`): data tables on the left, analyses on the right, every
  parameter explained with its source, and a **Code tab that writes the Python and R** for the
  data and the analysis. WPF/.NET 10, free Microsoft Store app. **Becoming Statistics+ (Ron, 2026-11-11):** the name
  is reserved and goes on the existing Store product. It becomes a learning program like PLC+ that follows the
  course topic by topic (Learn / Example / Exercise / Reference, about 100 items), with the calculator kept as the
  Workbench. PLC+'s `Learning.Core` becomes a shared package. Planned in its `docs/LEARNING-PATH.md` and
  `docs/DEVELOPMENT-PLAN.md` phases 7–16. **2.1.0, the first as Statistics+, live on the Microsoft Store 2026-11-24**
  (submitted 2026-11-23; tagged `v2.1.0`; https://apps.microsoft.com/detail/9MV608S7M9X6). **Readiness round 2026-12-01 (version 2.2.0)**:
  Learning Core 1.10.2 → 1.40.0; W.8 (the path hides left, F2, a Go menu), W.10 (feedback about a page), W.11 (Fold the parts), W.12
  (the Print tab), W.13 (EGN3443 and STA2023 guides mapped, Part III's outcomes added to `OUTCOMES.md`; STA3032's guide requested),
  W.14 (ScreenFit); W.8–W.10 had been marked built in the plan but were not in the code (corrected); W.9 n/a (no AI); UX review 0/3/9
  fixed; 753 tests; softwareplus.ai/statistle deployed; Part II "in development", Module 15 (Regression and DOE) its pilot next (D7);
  ⚠️ Ron: hand-test round 2026-12-01. **Module 15 Advanced Regression and Experimental Design written 2026-12-01** (Part II's pilot,
  D7; eight items; Nonlinear regression and Two-level factorial design new in the Workbench, built terms and the partial F-test in
  Multiple regression; 16–18 stay in development; Learning Core 1.40.1); **STA3032**'s guide (published 2026-12-01) mapped as the third
  column; ⚠️ Ron: round 2026-12-01b. **2.2.0 prepared for the Store 2026-12-01** (not 2.0.0: 2.1.0 is live; whole book free, no
  add-ons; `artifacts\Statistle_2.2.0.0_x64_bundle.msixupload`, 78.3 MB, family name checked; 816 tests, the Python cross-check run;
  ten new screenshots; listing and notes in `resources/`; softwareplus.ai/statistle says 2.2, deployed). The generated R has never been
  run (no R on the building machine; its REVIEW-LIST 4a, said in the testers' notes). ⚠️ Ron: WACK and upload, then Claude the rest of
  the submission. **Started 2026-09-08** from a copy
  of SMADA's core (`StatistleObject`, `Analysis`, the generic editor with help panel).
  `docs/PLAN.md`, `docs/DEVELOPMENT-PLAN.md`, `docs/METHODS-AND-SOURCES.md` (every statistic
  with its formula, source, Python and R). **Start with its `CLAUDE.md`.**
- **`LMS-2-Website\`** — turns an **IMS Common Cartridge course export** (`.imscc`) into a static
  **website** and publishes it to **GitHub Pages**: three steps in one window, no AI. The features
  exist inside PreseMaker; this is the straight line through them. WPF/.NET 10, free Microsoft
  Store app. **Started and built to phase 4 on 2026-09-14** — the conversion is verified against a
  real 135 MB Brightspace export of EGN3443 (19 sections → 149 pages in ~1.5 s), 61 tests green.
  The GitHub **token** route has not yet run against GitHub (Ron's hand-test 5); Git-only publish
  is tested against a local repository. Phase 5 is the Store. **Start with its `CLAUDE.md`.**
- **`GamifyPlus\`** — **Gamify+** (name reserved on the Microsoft Store): learning games for a
  class, published as ordinary web pages. A teacher with no technical background picks a game type,
  types the questions, and gets one self-contained HTML page per game plus a course website. A game
  **type** is three shareable files (`gametype.json`, `template.html`, `instructions.md`) — data,
  not code — so a new kind of game can be sent to a colleague or written by the AI. Students type
  their name and hand in a signed result line the app verifies (it shows who took part; it is not
  exam security, and the app says so). WPF/.NET 10, free Store app; AI goes through the shared
  `AiManager` package. Started 2026-09-17; "Course" became **Game File** (games in user-made
  groups, five sections, Play and Versions tabs), fourteen game types, AI draft/revise, and
  GitHub Pages publishing are built. On the Microsoft Store at
  https://apps.microsoft.com/detail/9nt6tccndc1v: 1.0.0 (tagged `v1.0.0`), then **1.1.0 live 2026-09-26** (tagged
  `v1.1.0`) — card games (Pyramath, Fractazmic-Rummy, I See Cards, Klondike), 3D games (Robot
  Golf), import a game and grow it by asking (Revise, Make my own version), Professor Ron; 550 tests
  green (identity `DeanEaglin.Gamify`, WACK PASS 23/24; release docs in `docs/release/`, privacy page
  `https://punchmonkeyserver.com/privacy/gamify`, revised for 1.1). **Start with its `CLAUDE.md`.**
- **`EasyPeasyRetirement\`** — **Retirement+** (renamed 2026-10-10): retirement "what if?" planner (when to retire, when to claim;
  Social Security, pensions, accounts, home, expenses; year-by-year projection with taxes and
  RMDs; scenarios compared side by side). All data local. WPF/.NET 10, Microsoft Store; repo
  `github.com/reaglin/EasyPeasyRetirement` (private). **Plan stage as of 2026-09-05** — no code
  yet; `docs/PLAN.md`, `docs/DEVELOPMENT-PLAN.md`, `docs/RULES-AND-SOURCES.md`. Copies SMADA's
  metadata-on-the-property core rather than referencing it. **Start with its `CLAUDE.md`.**

- **`TrafficLabPlus\`** — **TrafficLab+**: turns a real intersection, or a corridor of up to ~10,
  into a **web page with a live traffic simulation** like Ron's LPGA Traffic Lab artifact (kept in
  `reference/`). Roads from **OpenStreetMap** (not Google — its terms forbid deriving geometry);
  volumes typed, from **FDOT AADT**, or estimated by the AI (shared `AiManager`); the program
  previews the page, publishes to **GitHub Pages**, and students **hand in the link**. Classroom
  game + lab (budget, plan, scored test). The engine stays JavaScript because it runs in the page.
  WPF/.NET 10, free Store app; repo `github.com/reaglin/TrafficLabPlus`. Started 2026-10-09;
  **phases 0–7 built the same day** (engine matches LPGA exactly, one-file page; page opens blank as a
  puzzle, Submit plan → printout, name optional; `.trafficlab` study file, start screen, network editor
  with the page rebuilt beside it, New study with its budget, About; built-in examples LPGA and
  Four-Way; the Map section finds a place, loads its roads from OpenStreetMap and makes a study from
  up to ten chosen intersections; FDOT AADT counts fill a Florida study's volumes, AADT × K × D).
  Publishing decided: one GitHub Pages repo, every study unless marked "Don't publish", a summary
  page as the index. Phase 6 (the AI over AiManager 1.4.1: fill in the network, estimate traffic,
  write the challenge, coach — it only proposes), the icon (a traffic signal on a "+") and the privacy
  policy (live at softwareplus.ai/trafficlab/privacy/) done 2026-10-09. Ron plans the Store submission
  for 2026-10-10. Phase 7 (publish every ticked study to one GitHub Pages repository with a summary
  page) and the Store screenshots (tools/store-shots.ps1) done the same day. Ron's real publish worked
  2026-10-10. **Store package 1.0.0 built 2026-10-10** (identity `DeanEaglin.TrafficLab`, Store ID
  9P5NGQF4HRPD; packaging ported from Gamify+; release docs in `docs/release/`). WACK PASS 23/24;
  **1.0.0 live on the Microsoft Store 2026-10-10** (submitted and approved the same day;
  https://apps.microsoft.com/detail/9p5ngqf4hrpd; tagged `v1.0.0`). Its softwareplus.ai page links to
  the Store and plays two examples; the home page has its tile. **Next version (1.1)**, started
  2026-10-10: every page it makes has a footer, "Created with TrafficLab+ · SoftwarePlus.ai", both
  linked (Ron; plan 9.1, ✅ Ron 2026-10-10). **Start with its `CLAUDE.md`.**

- **`VideoStoriesPlus\`** — **VideoStories+** (name reserved by Ron 2026-10-10; StoryBuilder+ was taken):
  turns a person's spoken, phone-recorded story into a short captioned video (60–120 s): their own
  voice and face, photos placed on the words they illustrate, and AI cutaway animations the user makes
  in Google Flow from prompts the program writes. Guided steps (Story ▸ Record ▸ Transcript ▸ Plan ▸
  Pictures ▸ Assemble ▸ Produce ▸ Export), series templates, 16:9 + 9:16 + review copy + .srt; local Whisper with a
  cloud option; ffmpeg renders. WPF/.NET 10, free Store app; AI through the shared `AiManager`; repo
  `github.com/reaglin/VideoStoriesPlus` (private). The pilot, *AR Stories: Deep Hole*
  (`C:\Claude_Shared`, not shipped), is the test case. **Started 2026-10-10; phases 0–2 built the same
  day**: the render engine rebuilds Deep Hole from a story file (109.03 s against the pilot's 109.10 s),
  and the guided seven-step window with Series, Settings and About; Ron's hand-test of Deep Hole worked
  2026-10-10. **Phase 3 (transcription) built 2026-10-10:** Whisper on this computer (Whisper.net, DTW word
  times; Deep Hole within 0.05 s of the pilot's captions) or in the cloud through **AI Manager 1.5.0**
  (new: speech to text), the transcript editor, and the OneDrive question for where stories are kept; 74 tests
  green; ⚠️ Ron's hand-test 3. **Phase 4 (the AI) built 2026-10-10:** help with the telling, name checks, the plan
  proposed from the transcript (real Claude run on Deep Hole matched the pilot's structure and cuts), revision notes,
  photos placed on words, clip prompts with the pilot's rules, and **Cast & sets** — one library of characters (with
  permission, reference photos, every version and prompt), sets/locations and looks for all stories (Ron) — plus a
  guide to Google Flow / Veo; ⚠️ Ron's hand-test 4. **Phase 5 built 2026-10-10:** a beat editor (drag a picture onto
  the word it comes in on), clip review (frames, notes, where the action starts — it finds the pilot's gator wink), and a
  one-beat preview played in the window; ⚠️ Ron's hand-test 5. **Phase 6 built 2026-10-11:** step 7 Export — each finished file checked and marked current or out of date, which file to post where, the post text (AI optional, never gives the ending away), a YouTube thumbnail, copies to another folder; ⚠️ Ron's hand-test 6. **Phase 6b (Ron, 2026-10-12):** eight steps — 6 Assemble (photos and clips put on the beats' words, moved out of Plan), 7 Produce (rough cut + finished videos), 8 Export; every screen opens with its number, name and a "How to use this page" panel; the AI's suggestions at the bottom of every screen; Characters, Locations and Looks as three screens (Cast & sets is gone); step 5's list has thumbnails and PHOTO/CLIP badges; ⚠️ Ron's hand-test 7. **Phase 6c (2026-10-12):** Record and Transcript in numbered parts, help links to softwareplus.ai (pages still to write), the AI breaks the transcript into lines, each line becomes a beat, every kind of beat drawn as a wireframe; ⚠️ hand-test 8. **Phase 7 (the Store):** the sample story "My First VideoStory" ships in the program (Start ▸ Open the sample story); Ron hand-tested the application 2026-10-13; **Store package 1.0.0 built 2026-10-13** (identity `DeanEaglin.VideoStories`, Store ID 9NZWP2LCCPK7, 155 MB with FFmpeg and the sample; release docs in `docs/release/`, nine screenshots); WACK PASS 23/24 (2026-10-13); **submitted by Ron 2026-10-13** (FFmpeg source offer kept); **1.0.0 live on the Microsoft Store 2026-10-14**
  (https://apps.microsoft.com/detail/9nzwp2lccpk7; tagged `v1.0.0`); its softwareplus.ai page says "On the Microsoft Store", with Deep Hole and how it was made, and the home page tile fills the plus. Deep Hole will be the example on softwareplus.ai (Manny agreed). GPL ffmpeg ships beside it; no music (Ron). (The empty `StoryBuilderPlus\` folder can be deleted.)
  **Start with its `CLAUDE.md`.**

- **`MySocialPlus\`** — **MySocial+**: Ron's social media his way instead of the algorithm's — a
  topic tree on the left (roots **My Posts** and **My Friends**, more later), content on the right,
  a badge on every node with something new, everything in time order. Official APIs and RSS only
  (Bluesky, Mastodon, YouTube, RSS, Reddit fully; Facebook/Instagram limited to Ron's own posts —
  comment counts even where Meta hides names, which Ron finds worthwhile). WPF/.NET 10; AI through
  the shared `AiManager`. **Personal use, not a Store program; Bluesky first, then Facebook**
  (Ron, 2026-10-11). **Plan stage, started 2026-10-11** — `docs/PLAN.md`,
  `docs/DEVELOPMENT-PLAN.md`. **Start with its `CLAUDE.md`.**

- **`AccessibilityPlus\`** — **Accessibility+** (name reserved on the Microsoft Store by Ron, 2026-10-29):
  checks a **website** (URL), a **folder or file**, or an **`.imscc`** course export for accessibility,
  writes CourseBuilder+'s full report, then **suggests changes**, shows each as a **diff**, and makes the
  ones the person accepts (a URL's changes go to a downloaded copy). The engine is **copied from
  CourseBuilder+** and grows beyond it (WCAG 2.2, checks on the rendered page, …); later it becomes a
  shared package CourseBuilder+ moves to. WPF/.NET 10, free Store app; AI through the shared `AiManager`;
  repo `github.com/reaglin/AccessibilityPlus` (private). Identity `DeanEaglin.Accessibility`, Store ID
  9P89JG9TR6TB. Pass/fail line WCAG 2.1 AA, 2.2 reported beside it; no logins in 1.0. **Phases 0–1 built
  2026-10-29:** engine copied from PreseMaker `9acc2f3`, identical findings on all 13 real D2L exports, 102
  tests green, a first window that checks a `.imscc`; ⚠️ Ron's hand-tests 1–4. Assessment+ (CIATLE) holds a
  third, rules-only copy of the engine (`docs/ENGINE-SYNC.md`). **The editor built 2026-10-29** (phase 4, Ron hand-testing
  the same day): every fix shown as a change to approve, suggested words, colours, captions, buttons, assignments and
  discussions, list by type of problem, projects, putting the fixes into the course; 138 tests green. **1.0.0 live on the Microsoft Store
  2026-10-30** (https://apps.microsoft.com/detail/9p89jg9tr6tb; tagged `v1.0.0`; submitted 2026-10-29) (identity `DeanEaglin.Accessibility`, Store ID 9P89JG9TR6TB; release docs in
  `docs/release/`); **1.0.1** (Help ▸ About and every feature added 2026-10-30: the new main window, right-click Copy as HTML / paste instructions / Mark as completed with an upload icon, …) **live on the Microsoft Store 2026-10-31** (tagged `v1.0.1`; WACK PASS 23/24; its SoftwarePlus.ai page deployed the same day). **1.0.2** (Check for a new version, the form for every problem, Word/PowerPoint/PDF fixes, colour schemes, the AI check) **live on the Microsoft Store 2026-11-05** (tagged `v1.0.2`; WACK PASS 23/24; its SoftwarePlus.ai page deployed the same day; plan 7.15). **1.1.0 prepared 2026-11-22** (plan 7.16: the partner programs, the project file, Send feedback; AI Manager 1.9.0); **submitted for certification 2026-11-22; live on the Microsoft Store 2026-11-22** (tagged `v1.1.0`; its softwareplus.ai page deployed). Privacy policy, program page and
  help live on softwareplus.ai/accessibility/. **Start with its `CLAUDE.md`.**

- **`AlignmentPlus\`** — **Alignment+** (Ron, 2026-11-20): **Accessibility+'s twin for course quality** — checks a
  course (`.imscc`, folder, website) against a quality rubric for online courses (OSCQR by default and CVC-OEI, both
  CC BY 4.0; the QM rubric is © and not shipped; a college's own as a rubric pack), with **alignment** (outcomes →
  objectives → activities and assessments) at its centre, and fixes shown as diffs a person accepts. **Works on the same
  projects as Accessibility+**: the project folder in Documents is the shared ground (Accessibility+'s project list is in
  `%LOCALAPPDATA%`, which a second Store program cannot see); the shared code becomes `Eaglin.CourseProject`.
  **Phase 0 (the plan) 2026-11-20**: `docs/PLAN.md`, `docs/DEVELOPMENT-PLAN.md`. Ron answered the same day: **free**; not one
  rubric but **Alignment+'s own standards from what the public rubrics share**; projects from Accessibility+'s folder or
  `Documents\Course Projects` (a choice); one `.a11yproject` file; **EGN3443 the pilot**; Accessibility+ changes too and the two
  are listed as **partner programs** (Accessibility+ plan P.1–P.5). Private repo `github.com/reaglin/AlignmentPlus`.
  Store identity `DeanEaglin.Alignment`, Store ID 9NFGHG2RVK9G (https://apps.microsoft.com/detail/9NFGHG2RVK9G). **It never
  judges a course** (Ron, 2026-11-20): no ratings or "meets / does not meet" — only suggestions for improvement under the
  **eight areas**, drawn from what the public standards share (`docs/STANDARDS.md`: 49 shared by 3+ of 7 rubrics; the AI-use
  policy optional); every change made only at the instructor's request and adopted only on approval. **Phase 1 built
  2026-11-20**: the shared package `Eaglin.CourseProject` (above). **Phases 2–4 built the same day**: the course model and
  the standards as data; 38 rules under the eight areas with each suggestion's states (Suggested, Set aside, …); the
  objectives found in the pages (CLO numbers too), each verb's Bloom level, the alignment map the instructor confirms; and
  the **EGN3443 pilot window** (projects from both folders, Suggestions, Alignment map). **Phase 5 (the window) built the
  same day**: the course tree with counts, Area and Show filters, "Made in the LMS" apart from "Set aside", the report (HTML
  that passes Accessibility+'s checker, and CSV), two UX reviews fixed; 92 tests. **Phase 6 (the changes the instructor asks for: Make this change, the Document tab, changes on
  every document of a type, Upload status, editing any document, going back to the original, places to fill in in orange) built
  2026-11-21**; Ron tested every item 2026-11-21 ("All items tested"). **Store package 1.0.0 prepared 2026-11-21** (`packaging/`,
  `.msixupload` 69.3 MB; softwareplus.ai/alignment written, not deployed); icon A; softwareplus.ai/alignment live; **submitted for certification 2026-11-21**; **1.0.0 live on the Microsoft Store 2026-11-22** (tagged `v1.0.0`; its softwareplus.ai page and home tile link to the Store). **1.1.0 prepared 2026-11-22** (plan 8.4: partner programs, the project file, CourseBuilder+, Suggest with AI writing the whole page); **submitted for certification 2026-11-22; live on the Microsoft Store 2026-11-22** (tagged `v1.1.0`; its softwareplus.ai page deployed). **Start with its `CLAUDE.md`.**
- **`PLCPlus\`** — **PLC+** (Ron, 2026-11-04; free on the Microsoft Store, name to reserve in Partner Center): learn PLC programming at home, from electrical
  and logic basics to advanced ladder logic, with **simulated machines in place of real hardware**; the self-paced half
  of a PLC course (the lab is the other half), for students, a grant's faculty training cohort, and instructors who
  receive PDF progress reports. WPF/.NET 10, offline, many learners per computer with PIN-locked portable progress files.
  **Started 2026-11-04 from Ron's specification** (`docs/SPECIFICATION.pdf`). Its **`Learning.Core` is the shared
  learning engine** for this and Ron's other learning software: results, submission that works on every platform or
  straight to the instructor (like the Gamify+ games' signed result line), and many learners on one computer (Ron,
  2026-11-04). It becomes a `C:\nuget-local` package once a second program uses it. **Stay with what works** (Ron): MSIX on
  the Store, WPF drawing, .NET's own cryptography. **Phase 0 built 2026-11-04:**
  - the IEC engine on a simulated clock;
  - the grader;
  - the motor start/stop scene and challenge;
  - a first-look window.

  74 tests pass. **Ron answered the plan's 14 questions on 2026-11-04:**
  - JSON progress files; reports signed with the computer's key plus an optional class code;
  - the lab PLC is Allen-Bradley (the engine is compared against it, and Rockwell is the first dialect);
  - prerequisites are recommended, not enforced; the family's window layout;
  - no AI in Phase 1; Ron signs the content when it is published;
  - learners must back up their files; only the name is required on a report.

  ⚠️ Ron: hand-test 0. PLC+ reserved in Partner Center; repo public at https://github.com/reaglin/PLCPlus (2026-11-04). Phase 1 (engine: arrays, breakpoints, traces, reference programs R01–R11, the Allen-Bradley lab guide, which waits for the lab instructor) and **phase 2 (six simulated machines, each with a challenge, a working program and a common mistake) built 2026-11-04**; the window is a preview for the PLC instructors' review (`PLCPlus\docs\INSTRUCTOR-REVIEW.md`; self-contained zip in the gitignored `PLCPlus
eview\`); 130 tests. **Phase 3 (the ladder editor) built 2026-11-04**: "My program (edit it)" for every challenge, running live; 145 tests. **Phase 4 (the learning path) built 2026-11-04**: the family's tree-and-tabs window, 12 modules → items, each item with Learn / Example / Exercise / Reference tabs and the learner's status (Ron); drafts of modules 3 and 5, Markdown content with a validator, progress for one learner; 171 tests. The instructors review at **https://softwareplus.ai/plcplus/review/** (generated by `PLCPlus\tools\make-review-site.py`; Ron, 2026-11-04); examples will be similar machines, not the exercises' answers (Ron, D21). **Phase 5 (assessment) built 2026-11-04**: questions of five kinds on the module checks (find the fault on a faulted machine), Replay the failed test, timing and order in tests, mastery per outcome; 202 tests. **Phase 6 (learners and progress files) built 2026-11-05**: the start screen "Who is learning?", PIN-locked `.plcprogress` files in `%ProgramData%\PLCPlus\Learners` with a recovery code, wrong-PIN waits and auto-lock, import that combines two copies, required backups with reminders, the event log; My program and answers per learner; 229 tests. **Phase 7 (the dashboard) built 2026-11-05**: My progress at the top of the path (path map, module checks, review suggested, outcomes, time per module), totals and time on task always visible, text size per learner, Help on the web (softwareplus.ai/plcplus/help/, live) and Check for a new version; MVVM step 1 with CommunityToolkit.Mvvm (Ron); 236 tests. **Phase 8 (reports) built 2026-11-05**: Hand in a report, a signed
  and tagged PDF/A progress report per module check or of everything (PDFsharp, QRCoder; signed with the computer's key and an optional class
  code), the signed result line `PLC1|…`, Send to my instructor, the reports made, and File ▸ Check a report (for instructors); help page
  updated; 248 tests. **Phase 9 (content for Units 1–5) first drafts 2026-11-05**: modules 1–5 written with practice questions and checks,
  a typed-answer question (binary, hex, BCD), five example machines (each Example is a machine like its exercise's, D21), the outcomes
  list `docs/OUTCOMES.md`; 277 tests. **The instructors' release planned (D24, 2026-11-05)**: on the Store, hidden (direct link),
  modules 1–8 and 11, a testing guide at softwareplus.ai/plcplus/testing/. **Phase 10 first drafts 2026-11-05**: modules 6, 7, 8 and 11
  (50 items, 40 machines; TONR, thumbwheel, numeric display, cylinder, device faults, find-and-fix exercises), **Pop out** for Examples
  and Exercises (Ron); 374 tests. **Phase 11 (the release gate) built 2026-11-05**: a full UX sweep fixed, "preview" gone, version 1.0.0,
  Help ▸ Testing guide and feedback; ⚠️ Ron: the round manual test (`docs/MANUAL-TESTING.md`, top) on `manual-test\PLCPlus.exe`. **Phase 12 (the Store) built 2026-11-05**: the icon (a ladder rung with the amber "+" as its coil), MSIX
  packaging from Author+ (`packaging/`, 68.8 MB), `docs/release/STORE-SUBMISSION.md` and `LAB-INSTALL.md`, screenshots, and on softwareplus.ai
  the privacy policy and the instructors' testing guide; ⚠️ Ron: the Package/Identity/Name and Store ID from Partner Center, WACK, then submit
  (hidden, direct link). ⚠️ Ron: hand-tests 4–10, the outcomes, the instructors' review of modules 1–5; send reviewers the
  review address ending `?user=yes`. Question 15 waits for the faculty's use cases (Ron).
  **1.1.0 live on the Microsoft Store 2026-11-24** (submitted 2026-11-23; the PlusBooks' window, Send feedback, 1.0.1's features; tagged `v1.1.0`). **2.0.0 prepared 2026-12-01** (the planned 1.2.0, renumbered for the core changes): all twelve modules (9 analog and PID, 10 Structured Text, 12 industrial systems), the five free Tools, W.8–W.14, Learning Core 1.40.1; free, no add-ons; `artifacts\store\PLCPlus_2.0.0.0_x64_bundle.msixupload` (69.6 MB); softwareplus.ai/plcplus says 2.0; ⚠️ Ron: WACK and upload, then Claude the rest of the submission. **Readiness round 2026-12-01** (next version **1.2.0**, no package until Ron confirms): Learning Core 1.40.0 with `Eaglin.Learning.Wpf`; W.8–W.14 built in the code (the plan had claimed W.8–W.10 without them); **the five free Tools** (D8: a free ladder editor on any of the book's machines, the number converter, the truth table and logic rung, Ohm's law, Check a report); **the outcome map** (D9: ETS1542C, ETS2542C, ETS1542, ETS2544C; ETS1540's guide requested); question 15 (a) and 13.14's close calls accepted (D4); softwareplus.ai/plcplus updated; 379 tests; modules 9, 10 and 12 stay in development and are written next (D3). ⚠️ Ron: hand-test 19.
  **Start with its `CLAUDE.md`.**
- **`AppliedDatabasePlus\`** — **AppliedDatabase+** (name reserved on the Microsoft Store by Ron; started 2026-11-16): the third
  **PlusBook**, after PLC+ and Statistics+. Follows **Applied Database I** (COP4708, https://reaglin.github.io/COP4708/, 16 modules
  ending in the Sandpiper Cove project) topic by topic; **Applied Database II** is added when Ron generates its site. The subject's
  half is a real database inside the program (SQLite) with labs: SQL (answers checked against the reference SQL's results, with
  hidden data), Design (FDs, keys, normal forms, decompositions), ER, Concurrency (a schedule simulator) and Security, plus a
  Workbench. WPF/.NET 10, free Store app, on the Learning Core packages; the window comes from PLC+'s `Learning.Shell`.
  **Phase 0 (the plan) 2026-11-16**; Ron answered the same day: SQLite with notes on SQL Server, MySQL, PostgreSQL and Oracle,
  Module 11 the pilot, crow's foot in a short typed notation, Python, a sister shelter for the capstone. Identity
  `DeanEaglin.AppliedDatabase`, Store ID 9MWB6HZ97L8W (https://apps.microsoft.com/detail/9MWB6HZ97L8W); repo
  `github.com/reaglin/AppliedDatabasePlus` (private). **Phases 1–3 first pass built 2026-11-16:** the window from PLC+'s `my-notes`
  branch on Learning Core 1.5.0 and AI Manager 1.9.0, the SQL engine and grader (SQLite 3.54, hidden data, probes, recognised
  mistakes), the SQL lab on Example/Exercise, Start here; UX review fixed; 86 tests; ⚠️ Ron: hand-test round 1
  (`manual-test\AppliedDatabasePlus.exe`). **2026-11-17:** every Example is something to try with a picture (Ron's hand-test round 2 passed); Modules 0–11 of Part I written (8–10 the same day: DDL Examples draw what the SQL built and put its rules to the test); COP4709 mapped as Part II. **2026-11-18:** Modules 12–16 written, so Part I is complete: a Concurrency lab (Module 13) and a Security lab (Module 15), the capstone on a sister shelter (Heron Bay); Learn pages' Try it buttons as in PLC+ and Statistics+; Store package 1.0.0 built (`packaging/`, icon candidate C), SoftwarePlus page committed, not deployed; 541 tests. ⚠️ Ron: hand-test round 4, the icon, the deploy, WACK, submit. **Tools for 1.1.0 built 2026-11-18** (plan phase 14): the SQL tool (your own database, what SQL does stays, CSV in/out, save) and the ERD tool (notation drawn as you type, PNG/SVG, Make these tables), from a Tools row, a Tools menu and the start screen; the tools close for the next learner (Switch learner asks, the idle lock hides them); Ron's hand-test round 5 passed 2026-11-18; the tools' help pages live on softwareplus.ai 2026-11-18; **1.0.0 and 1.1.0 live on the Microsoft Store 2026-11-19** (tagged `v1.0.0`, `v1.1.0`; its softwareplus.ai page shows the tools). **Part II (COP4709) in four batches, released as ready (Ron, 2026-11-23):** batch A, Modules 17 Getting Started and Review and 18 ETL and Query, written 2026-11-23 from the course export, with a written piece on the Laboratory tab and links back to Part I (↩ Back); 634 tests; ⚠️ Ron: hand-test round 7 ("Looks good, continue"). **Batch B written 2026-11-23:** Modules 19–22 (procedures, functions, transactions, cursors) with **the Python lab** (Python 3.14, standard library only, 23 MB, on Learning Core 1.11.1's database checks); 639 tests; ⚠️ Ron: hand-test round 8. **Batch C written 2026-11-23:** Modules 23–27 (reporting, lookup tables, aggregation, full-text indexing on FTS5, performance with plan tests); UX review fixed; 644 tests; ⚠️ Ron: hand-test round 9. **Batch D written 2026-11-23, so Part II is complete:** Modules 28–31 (security, data analysis with window functions, MongoDB in the new Document lab, the summary and its case); UX review fixed; 653 tests; rounds 6–10 passed (Ron, 2026-11-24). **1.2.0 prepared 2026-11-24** (Part II, the Python and Document labs, the PlusBooks' window, Send feedback; the path's descriptions reworked; `.msixupload` built); round 11 and WACK passed; submitted for certification 2026-11-24; **1.2.0 live on the Microsoft Store 2026-12-01** (Ron; tagged `v1.2.0`). **Readiness round 2026-12-01 (1.3.0, Learning Core 1.40.1):** W.8–W.10 had been marked built without the code; built with W.11–W.14 (Hide menu, Ask the AI tab, feedback about a page, Fold the parts, the Print tab, the courses each module meets, 1280 × 720); outcomes mapped to COP4708/COP4709 (the book's own) and the statewide COP2700 and COP4710 guides (CTS2433, CTS2445, COP3703, CGS1540 requested, then mapped the same day); D4 closed Q7–Q10 and S1–S4; site deployed; ⚠️ Ron: hand-test round 12. **2.0.0 prepared 2026-12-01** (the planned 1.3.0, numbered 2.0 for the core changes; free in full, no add-ons; `artifacts\store\AppliedDatabasePlus_2.0.0.0_x64_bundle.msixupload`, 95.6 MB; the listing in `docs/release/STORE-SUBMISSION-2.0.0.md`; ten new screenshots; 660 tests; softwareplus.ai/applieddatabase says 2.0); ⚠️ Ron: WACK and upload, then Claude the rest of the submission. **Start with its `CLAUDE.md`.**
- **`PythonPlus\`** — **PythonProgramming+** (was **Python+**, reserved by Ron 2026-11-18; renamed 2026-11-23 at the PSF's request, a new Store product): the fourth **PlusBook**. Follows
  **Programming for Engineers** (EGN3214, https://reaglin.github.io/EGN3214/, 10 modules, 73 topics) topic by topic, from a
  first program to NumPy, Matplotlib, pandas, SciPy and scikit-learn. The subject's half is **a real Python inside the program**
  (CPython 3.14 with those libraries, offline; each run its own process): an editor, a **Stepper** that replays a run line by
  line with the variables and objects drawn, and exercises checked by running them against the reference solution with hidden
  tests (output, calls, values, code structure, plots, files). WPF/.NET 10, free Store app, on Learning Core 1.40.0 (2026-12-01), the window
  from AppliedDatabase+. Identity **`DeanEaglin.PythonProgramming`**, Store ID **9NNW39ZSGGGN** (https://apps.microsoft.com/detail/9NNW39ZSGGGN); Python+ was `DeanEaglin.Python`, 9PGZ83LZ3HD1. **Phase 0 (the plan) and phase 1 (the Python inside: 3.14.8 and the five libraries, 292 MB; works read-only; Ron's hand-test round 1 passed) 2026-11-18; phases 2–5 the same day** (the checker with hidden tests and recognised mistakes, the window from AppliedDatabase+ with the code workspace, the Stepper, Start here and the Module 3 pilot, UX review fixed, 68 tests; **Modules 1–10 written the same afternoon** (the whole book, 75 topic items; 71 tests). **Ron's hand-test rounds 2 and 3 passed 2026-11-18**: "functional and incredibly easy to use"): `docs/PLAN.md`, `docs/LEARNING-PATH.md`,
  `docs/DEVELOPMENT-PLAN.md`; The PSF trademark email sent by Ron 2026-11-18 (answer awaited); The assignments `.imscc` read 2026-11-18: examples of the kinds of problems
  the book should have (Ron); eight examples added. ⚠️ Ron: those examples; the outcomes. **Store package 1.0.0 prepared 2026-11-22** (Ron: free, always, so the name needs no PSF answer; `packaging/` from DataStructures+; icon B, plum, a code window with `>` and "+"; the PSF trademark notice in About, the listing and the site; Help ▸ Send feedback; `.msixupload` 188.5 MB; public and discoverable; softwareplus.ai/python live); WACK run by Ron; **submitted for certification 2026-11-22** (public, discoverable, free). **Renamed PythonProgramming+** (2026-11-23: the PSF plans a Python+ of its own and asked for this name; Ron agreed and reserved it as a new product): the program, content, package and tiles renamed and on Learning Core 1.10.1 the same day; code names, folders and softwareplus.ai/python stay; site pages written, not deployed; **1.0.0 live on the Microsoft Store 2026-11-24** (submitted 2026-11-23; tagged `v1.0.0`; softwareplus.ai/python deployed the same day). **2.0.0 prepared 2026-12-01** (the planned 1.1.0 renumbered for the core changes): Part II · Advanced Python Topics (Modules 11–15) written, Part III in development, the Python scratchpad, W.7–W.14 on Learning Core 1.40.1; free, no add-ons; `.msixupload` built (189.0 MB); ⚠️ Ron: WACK and upload, then Claude the rest of the update. **1.1.0, the readiness round, 2026-12-01**: the Python scratchpad (a free Tool), Learning Core 1.40.0 (from 1.10.2), and the PlusBook window rules the code lacked (W.7–W.14: the menu hides left, Ask the AI on its own tab, feedback about a page, Fold the parts, a Print tab with code kept as written, the outcomes mapped to EGN3214 and COP1000 with the COP2034/COP2047/COP1047C guides requested, 1280 × 720); D4 accepted; Parts II and III stay in development (D3); ⚠️ Ron: hand-test round 7, then the 1.1.0 package. Python+ withdrawn and deleted by Ron 2026-11-23; the PSF informed by Ron 2026-11-24 (the PSF suggested the name). Real CPython and Module 3 as the pilot (Ron, 2026-11-18). Repo `github.com/reaglin/PythonPlus` (private). **Start with its `CLAUDE.md`.**
- **`DataStructuresPlus\`** — **DataStructures+** (name reserved on the Microsoft Store by Ron, 2026-11-18): the fifth
  **PlusBook**. Follows **Data Structures** (COP3530, https://reaglin.github.io/COP3530/, 15 modules, 94 topics) topic by
  topic. **One book in three languages** (Ron, 2026-11-18): every example and exercise in Python, JavaScript and C (C from
  1.1), chosen by the learner or the course pack, with a side-by-side view to learn the other languages; Ron's own course stays
  in JavaScript (it leads to COP4813). Run, Check and the Stepper as in Python+, plus a structure view (nodes and arrows),
  sorting played back as bars and a Big O lab. Python through Python+'s engine made a shared package; JavaScript through Jint;
  C through TinyCC. **Phase 0 (the plan) 2026-11-18**: `docs/PLAN.md`, `docs/LEARNING-PATH.md`, `docs/DEVELOPMENT-PLAN.md`;
  Ron answered 2026-11-18: Module 12 the pilot, Jint, an item completes in any language, JSFiddle submissions until he has
  tested the book (handing in from the book is the long-term goal); building starts after Python+'s hand-test round 2.
  **Phase 1 built 2026-11-18** (Ron: start, Python+ passed): the shared Python engine `Eaglin.Learning.Python` 1.7.0 in
  LearningCore, Python+ moved to it. **Phase 2 (the Jint spike) built the same day**: JavaScript runs in its own process,
  traced in the same records as Python; Run 160–177 ms (`docs/JINT-SPIKE.md`). Ron agreed to Jint. **Phase 3 (one check for every language: values and
  structure snapshots, rules such as an ordered BST or a heap) built the same day**; 47 tests. Ron approved `docs/CONTENT-FORMAT.md`
  2026-11-19. **Phase 4 (the window) built 2026-11-19**: Python+'s window renamed, a Language picker (Python / JavaScript) and side
  by side, Run / Check / Step through in both, and the structure view (lists, linked lists, trees, heaps, hash tables, graphs drawn
  as nodes and arrows, in the Stepper and in Check); Start here and a Module 12 preview; UX review fixed; 83 tests. **Ron's round 1
  (2026-11-19):** the Language box outlined, Module 1 item 1.1 *Choosing your language*, the drawings beside the code (an Example draws
  on opening, every Run draws), Python the default, softwareplus.ai/datastructures published; 84 tests; **Ron's round 2 passed 2026-11-19** ("The drawings now work"; "language is obvious").
  **Phase 5 (Module 12 in full, the pilot: seven topics and the module check) built 2026-11-19**; Store identity
  `DeanEaglin.DataStructures`, Store ID 9N6VT9FL4JWN (https://apps.microsoft.com/detail/9N6VT9FL4JWN). Ron's round 3 passed ("Module 12 is good"); **Modules 1–15 all written 2026-11-19** (phase 7: 105 topic items and 15 module checks, tested in both languages, UX review fixed); ⚠️ Ron: hand-test round 4 (`manual-test\DataStructuresPlus.exe`). **Store package 1.0.0 built 2026-11-19** (`packaging/`, ported from AppliedDatabase+; icon B, indigo, Ron's choice; `.msixupload` 190.5 MB; privacy and program page live on softwareplus.ai); WACK passed; submitted for certification 2026-11-19 (free, direct link only, for his testers); **1.0.0 live on the Microsoft Store 2026-12-01** (Ron; tagged `v1.0.0`; listed on softwareplus.ai like the other books). **Readiness round 2026-12-01 (1.1.0)**: Learning Core 1.7.0 → **1.40.1** with the PlusBooks' window merged from PythonProgramming+'s (W.1–W.5, W.7–W.14: the start screen in sections, PlusBook Tools with a Tools row, Hide menu and help, the Ask the AI tab, feedback about a page, a Print tab in the learner's language, the COP3530 outcome map, 1280 × 720), Help ▸ Send feedback with its privacy section live, the structure playground on the ToolShelf; the other statewide data-structures guides requested; UX review fixed; ⚠️ Ron: hand-test round 6; no Store package until Ron confirms; C, sorting bars in Examples and the Big O lab in development. **2.0.0 prepared 2026-12-01** (the planned 1.1.0 renumbered for the core changes; free, no add-ons; the six new course guides mapped, seven columns on each module page; `.msixupload` 190.6 MB); ⚠️ Ron: WACK and upload (visibility his choice: 1.0.0 went out direct link only), then Claude the rest of the update. Repo `github.com/reaglin/DataStructuresPlus` (private).
  **Start with its `CLAUDE.md`.**
- **`WebDevelopmentPlus\`** — **WebDevelopment+** (name reserved on the Microsoft Store by Ron, 2026-11-20): the sixth
  **PlusBook**, **chosen for its audience** (Ron, 2026-11-20: the widest technical audience gives the most feedback on the
  PlusBook idea and the Learning Core, which he wants settled in the next few months; Hydrology+ set aside — it would be a new
  product, not a SMADA rename). Follows **Web Systems I** (COP4813, https://reaglin.github.io/COP4813/, 14 modules, 88 topics,
  all client-side) topic by topic. The subject's half: the site's files beside the **live page** in WebView2, device widths,
  Inspect (DOM tree, box model, which rule won), and Check my answer in a hidden browser (DOM, computed styles per width,
  simulated input, canvas pixels, animation on a controlled clock, accessibility from Accessibility+'s engine), with jQuery,
  Bootstrap, Chart.js and a pretend API answering offline. WPF/.NET 10, free Store app. **Phase 0 (the plan) 2026-11-20**:
  `docs/PLAN.md`, `docs/LEARNING-PATH.md`, `docs/DEVELOPMENT-PLAN.md`, `docs/REVIEW-LIST.md`; its phase 1 moves the shared
  pieces (Tools, the Example tab's examples, the Help menu's shared items) into the Learning Core first. Ron answered the
  questions 2026-11-20 (Module 4 the pilot, WebView2, students hand in their GitHub Pages URL, 1.0 public with Modules 1–6,
  copy Accessibility+'s engine). **Phase 1 built 2026-11-20:** Learning Core 1.9.0 with the new `Eaglin.Learning.Wpf`
  (Tools, Check for a new version, Send feedback) and the shared Example splitter. **Phase 2 built the same day:** the browser
  inside (`docs/BROWSER-SPIKE.md`: offline, CDN libraries, pretend API, console, widths, a controlled clock; a check at three
  widths 42 ms); Ron agreed 2026-11-20. **Phase 3 (the check) built the same day** (`docs/CONTENT-FORMAT.md`: tests written once, run on the reference and the learner; a whole check 113 ms); **Phase 4 (the window) built the same day**: the web workspace (files and the live page, widths, console with a CSS check, Inspect, Check my answer), Start here and a Module 4 preview, UX review fixed; 41 tests. Ron's hand-test round 1 passed 2026-11-20. **Phase 5 (Module 4 in full, the pilot) built the same day**; Round 2 passed ("This is the correct shape"). **Phase 6 (the Tools) built the same day**: the Playground, the contrast checker, Publish to GitHub Pages, Check my published page (the hand-in route); ⚠️ Ron: hand-test round 3 (a real publish) and question 10. **Phase 7.1 written the same day**: Modules 1–3, 5 and 6 (the 1.0 release's modules) to the pilot's pattern, content review fixed; Ron's rounds 3 and 4 passed 2026-11-20; question 10 answered (the token only in the signed-in learner's progress file). **Phase 7.2–7.4 written the same day: Modules 7–14, so the whole book is written**, content review fixed; ⚠️ Ron: hand-test round 5. **Phase 8 (reports: the pages drawn, the written pieces, the outcomes) built the same day** on Learning Core 1.10.1; 60 tests; ⚠️ Ron: hand-test round 6. Identity `DeanEaglin.WebDevelopment`, Store ID 9NSV6R442B0M (https://apps.microsoft.com/detail/9NSV6R442B0M). Private repo `github.com/reaglin/WebDevelopmentPlus`.
  **Part II (Ron, 2026-11-22): Web Systems II (COP4834,
  https://reaglin.github.io/COP4834/)** — the basics of client-side programming and its environments (the book's own Modules
  15–16), then managing and executing a web project (course Modules 1–15 as book Modules 17–31); mapped 2026-11-22 (plan
  phase 12); Ron answered the questions the same day (earned value from labour only). **All of Part II built 2026-11-22**: a pretend
  REST server inside the book, CRUD and learner-written-tests exercises, React and Vue offline, the **Project tool** (stories, PERT,
  budget, sprints, burndown, SPI/CPI, risks), Modules 15–31 written and every exercise passing in the hidden browser; reviews
  fixed; **round 7 passed (Ron, 2026-11-22)**. In the book the parts are **Web Systems I – Client Side** and **Web Systems II –
  Server Side** (no course codes), Module 15 is Client Side Programming Review. Next version (plan phase 13): a **Web Technologies**
  section and the Project tool grown from testers' feedback. **Part III · Web Technologies built 2026-11-22**
  (Ron): stand-alone Modules 32 jQuery, 33 Bootstrap, 34 React, 35 Vue, 36 JSON, 37 Node.js, a page per part saying more
  technologies will be added based on demand; review fixed; round 8 passed (Ron, 2026-11-23). **Parts that fold** (2026-11-23, plan 13.3): each part holds its modules in the path and opens on its own, Show the parts only folds them all; round 9 passed (Ron, 2026-11-23). **PlusBook Tools** (plan 13.4): My progress, reports, notes, glossary and tools in one folding row first in the path, the path's totals and key at the bottom, folding down to its title (plan 13.5); help folds to the right (13.6); 76 tests; round 10 passed (Ron, 2026-11-23: "It all works"). **Each part of the window its own colour** (plan 13.9, W.5 in every PlusBook): PlusBook Learning (the path) light green, help light blue, the start screen in coloured sections with About PlusBooks; rounds 11–12 passed (Ron, 2026-11-23: "This is good"). **Store package 1.0.0 prepared 2026-11-23** (the whole book, Modules 0–37; public and discoverable; icon A, `< + >` with an amber "+" on teal; `packaging/` from DataStructures+, `.msixupload` 84 MB; pre-release UX sweep fixed, 81 tests; softwareplus.ai/webdevelopment with help and privacy); submitted for certification 2026-11-23; **1.0.0 live on the Microsoft Store 2026-12-01** (Ron; tagged `v1.0.0`). **These window changes (parts that fold, PlusBook Tools, the path's block folding down, help folding right) are a **PlusBook core requirement** and go to every PlusBook with its next version (Ron, 2026-11-23; Learning Core `docs/PLUSBOOK-FEATURES.md`; WebDevelopment+ plan 13.7; section "The window's room", W.1–W.4, in each book's plan and Learning Core's). **1.0.0 live on the Microsoft Store 2026-12-01** (tagged `v1.0.0`). **Readiness round 2026-12-01: 1.1.0 on Learning Core 1.40.1** (no package until Ron confirms): W.8–W.10 (claimed in its plan, missing in the code) built with W.11–W.14 — the menu hides left, Ask the AI tab, feedback about a page, Fold the parts, the Print tab, the courses table (Parts I and III → COP4813, Part II → COP4834; six lower-division web guides requested), 1280 × 720; 21.3's example that was its exercise's answer rewritten; UX review fixed; ⚠️ Ron: hand-test round 14 and the outcome mapping.
  **2.0.0 prepared for the Store 2026-12-01** (the planned 1.1.0; Learning Core 1.40.1, the PlusBooks' new window W.8–W.14, Print, the course tables for COP4813 and COP4834, 21.3's Example rewritten; `artifacts\store\WebDevelopmentPlus_2.0.0.0_x64_bundle.msixupload`, 84.1 MB; free, no add-ons); ⚠️ Ron: WACK and upload.
  **Start with its `CLAUDE.md`.**
- **`CollegeAlgebraPlus\`** — **CollegeAlgebra+** (name reserved on the Microsoft Store by Ron, 2026-11-24; free): the seventh
  **PlusBook**, and the first on a subject Ron knows but does not teach — from the arithmetic algebra is built on to the end of
  Florida's **College Algebra (MAC1105)**. No course site to follow: the destination is the MAC1105 statewide description and
  Miami Dade's MAC1105 competencies. **Two Parts** (Ron): **I · Algebra Foundations** (Modules 1–13) and **II · College
  Algebra** (Modules 14–27); **Part II is built first** (1.0), Part I follows; matrices left out for now. The subject's half:
  typing math shown typeset, a checker that understands algebra (values and forms), **Show my work** (each line checked, the
  recognised mistake named), a grapher, and generated problems (New problem, mastery after a run). **Original content only**:
  the OpenStax algebra books are now CC BY-NC-SA with a no-generative-AI clause, so they are linked as free reading, never
  copied or given to the AI. Reviewers' feedback (Ron is finding several) goes into the next cycle as it arrives. **Phase 0
  (the plan) 2026-11-24**: `docs/PLAN.md`, `docs/LEARNING-PATH.md`, `docs/DEVELOPMENT-PLAN.md`; private repo
  `github.com/reaglin/CollegeAlgebraPlus`. **Phase 2 (the engine trial) built the same day**: its own checker marks answers
  (90/90 on equivalence, 0.05 ms), SymPy computes reference answers when the content is built (56/56 on solving; not shipped),
  AngouriMath decides irreducible factors; 159 tests (`docs/ENGINE-SPIKE.md`); Ron agreed the design 2026-11-24. **Phase 1 (the math display) built the same day**: XAML-Math in the
  PlusBooks' page view, spoken math, worked steps lined up at =; 193 tests; ⚠️ Ron: try `manual-test\trials`. **Phase 3 (the check) built
  the same day**: templates and seeds with SymPy computing every answer at build time, Check my answer with 18 forms, Show my work
  line by line, 43 recognised mistakes, the content check (16 templates, 2,635 problems, clean); 355 tests; ✅ Ron: "it works well".
  **Phase 4 (the grapher) built the same day**: WPF-drawn graphs with marks, axes that choose themselves, trace, zoom, sliders,
  graphs in words, `[[graph: …]]` figures, graph items drawn and checked; 435 tests; ✅ Ron: "This works very well". **Phase 5 (the window) built the same day**: WebDevelopment+'s
  PlusBook window with the math workspace (typing with live typesetting and a palette, Check my answer, Show my work, the grapher beside, New
  problem, three right in a row), math in every page and question, the grapher as a Tool, Start here (0.1–0.4) and a Module 20 preview;
  ⚠️ Ron: hand-test round 1 (`manual-test\CollegeAlgebraPlus.exe`, `docs/MANUAL-TESTING.md`). Ron kept the grapher beside
  Exercises and agreed to XAML-Math (2026-11-25). **Phase 6 (the pilot) built 2026-11-25**: **faded worked examples** (each template's
  worked solution, checked when the content is built; the Example shows every step, then fewer), Module 14's quadratic-equation items
  and **Module 20 in full** with its module check; 30 templates, 4,820 problems; content and UX reviews fixed; 471 tests; ⚠️ Ron:
  hand-test round 2 — ✅ Ron 2026-11-25 ("This is the correct shape"). **Phase 7.1 written 2026-11-25**: the rest of Module 14 and
  **Modules 15–19 in full** (each item a Learn page, a faded worked Example and a generated Exercise; module checks), engine gaps the
  writers found fixed; 77 templates, 13,506 problems; content and UX reviews fixed; 486 tests; ✅ Ron: round 3. **Part I listed, In
  development** (Ron, 2026-11-25). **Phase 7.2 written 2026-11-25: Modules 21–27, so all of Part II is written** (the capstone with a
  written piece; ≈ and rounded answers shown rounded); 140 templates, 24,548 problems; reviews fixed. **W.8–W.10 built the same day**
  (from GeneralChemistry+: the menu hides left, Ask the AI (optional) on its own tab, Send feedback about this page with `&module=`);
  492 tests; ⚠️ Ron: hand-test round 4 (Ron: "this is really good", about half of Part II tried). **Part I · Algebra Foundations
  written before the release** (Ron, 2026-11-25: the math faculty say it will be the most important part): Modules 1–13, 119
  items and 13 module checks, instructor reviews and a UX review fixed; the engine for Part I (signs kept as written, lowest
  terms, ÷ left to right, gcd in templates, "item 11.3" links); 259 templates, 44,797 problems; 534 tests; ⚠️ Ron: hand-test
  round 5, then the math faculty (`docs/REVIEWER-NOTES-PART1.md`). **1.0.0 prepared for the Store 2026-11-25** (Ron: to the Store and
  in front of math professors, marked "still in testing" in the program and the listing): the placement check (0.5), `docs/OUTCOMES.md`,
  icon B (Ron's choice: a parabola on thin axes, the amber "+", on blue), `.msixupload`, softwareplus.ai/collegealgebra with a faculty testers' guide
  (/collegealgebra/testing/); **WACK passed and 1.0.0 submitted for certification 2026-11-25** (public, free); ⚠️ Ron: say when it is
  live (then the home page tile, `apps.json`, tag `v1.0.0`). **2.0.0.0 prepared 2026-12-01** (replaces 1.1.0, never submitted; Learning Core 1.40.1;
  the free equation solver and matrix calculator, W.11–W.14; **Part II stays free, as in 1.0.0** — no add-on exists yet and a placeholder would have
  locked Part II for 1.0.0's learners, so the paid Part II is a 2.0.x, a decision for Ron, plan 13.6; `artifacts\store\CollegeAlgebraPlus_2.0.0.0_x64_bundle.msixupload`,
  76.3 MB); ⚠️ Ron: WACK and upload, then Claude the rest of the submission. Store identity
  `DeanEaglin.CollegeAlgebra`, Store ID 9N9PJMBVZ42L (https://apps.microsoft.com/detail/9N9PJMBVZ42L). **Readiness round 2026-12-01** (1.1.0, no Store package): Learning Core 1.12.0 → 1.40.1; W.11 Fold the parts, W.12 the Print tab, W.13 the courses on each module's page, W.14 every screen at 1280 × 720 built; floridacourserepo.com has no guide for MAC1105, MAT1033, MAT0018, MAT0028 or MAT0022 (all requested 2026-12-01), so `tools/make_outcomes.py` maps to Miami Dade's competencies: Part II → MAC1105, all 37 met; Part I → MAT1033, 43 of 43 (three in part); matrices out by design; the move to the shared math package (plan 12.1) left as its own round; site page updated; ⚠️ Ron: round 9. **Start with its `CLAUDE.md`.**
- **`HumanAnatomyPlus\`** — **HumanAnatomy+** (name reserved on the Microsoft Store by Ron, 2026-11-24; identity
  `DeanEaglin.HumanAnatomy`, Store ID 9P18W6QBG8R1, https://apps.microsoft.com/detail/9P18W6QBG8R1): the eighth **PlusBook**, chosen
  because its style differs most from the others — **Human Anatomy and Physiology I and II** (Florida's **BSC1085 / BSC1086**),
  both as combined courses with lab (**C**, as at Daytona State) and as lecture plus a separate lab (**L**). A subject Ron
  does not teach. The subject's half is pictures and names: **the Atlas** (labelled figures and a 3D body from BodyParts3D,
  CC BY 4.0), **a term checker** (synonyms, forgiving spelling, never a confusable like ilium/ileum), **the
  Microscope** (histology slides), **the Physiology lab** (simulated nerve, muscle, heart, lung, kidney experiments on our own
  models), Try it on yourself, cases, spaced-review flashcards and eight **Lab practicals**. OpenStax A&P 2e and the HAPS
  outcomes are CC BY-NC-SA: linked or referenced only. **Phase 0 (the plan) 2026-11-24**: `docs/PLAN.md` (D1–D15),
  `docs/LEARNING-PATH.md` (two Parts, 30 modules), `docs/DEVELOPMENT-PLAN.md`; local repo only. Ron answered every question the same day:
  the name HumanAnatomy+, **free**, **one book** for lecture and lab, **Part I first**, **Module 12 Skeletal muscle the pilot**,
  **a reviewer from the Biology Department** (slower than Ron's own feedback, so their comments go into the next cycle), Ron
  working on **photographs from the A&P lab** (`docs/PHOTO-GUIDE.md`), and the trials (phases 1–4) run alongside
  CollegeAlgebra+ while the content waits for CollegeAlgebra+ 1.0. Private repo `github.com/reaglin/HumanAnatomyPlus`.
  **Phase 1 (the Atlas trial) built 2026-11-24** (`docs/ATLAS-SPIKE.md`): figures as SVG regions or pixel masks on layers, the long
  bone and skin drawn by the book, the heart, skeleton and arm muscles rendered from BodyParts3D and labelled by the program,
  the 3D skeleton and arm (HelixToolkit.Wpf), Explore / Find it / Name it / Label; UX review fixed; 22 tests; ⚠️ Ron: trial round 1
  (`manual-test\trials\AtlasTrial.exe`). **The testers' Store version built 2026-11-25** (Ron: "Continue until we get to a testable version for the store, that is
  the way I will have to get it to the testers"): the book's window with the atlas workspace, the term checker (synonyms, slips,
  never another structure or a look-alike; 2,395-line check set), the muscle bench, Start here and **Module 12 in full**, the rest
  listed as coming later; accuracy and UX reviews fixed; 44 tests; `.msixupload` 72 MB (icon A, burgundy, Ron to choose);
  softwareplus.ai/anatomy live (hidden from the home page). ⚠️ Ron: hand-test round 2 (`manual-test\HumanAnatomyPlus.exe`), WACK,
  submit hidden (`docs/release/STORE-SUBMISSION.md`). **All of Part I written 2026-11-25/26** (Ron: "Can you do similar for all of Part I?" — an A&P
  instructor liked the approach): Modules 1–18 by eight writers in parallel, the nerve bench, new rendered figures and 3D models
  (skull, lower-limb muscles); 957 structures, 20,724 name checks, 47 tests; the not-yet-submitted 1.0.0 `.msixupload` (79 MB) now
  carries Part I; the writers' uncertain points in `docs/REVIEWER-NOTES-PART1.md`. W.8–W.10 built, round 4 passed; **1.0.0 submitted for certification 2026-11-25** (public, discoverable, free); **1.0.0 live on the Microsoft Store by 2026-11-27** (tagged `v1.0.0`; its softwareplus.ai page and home tile link to the Store). **2.0.0 prepared 2026-12-01** in place of the held 1.1.0 (never submitted): Part II sold as the $14.99 add-on 9NQ2P0CBFJVC, the free tools, Learning Core 1.40.1 (Print, the courses each module meets, 1280 × 720), the new topics and the fetal pig pages; `HumanAnatomyPlus\artifacts\store\HumanAnatomyPlus_2.0.0.0_x64_bundle.msixupload` (79.5 MB); the 2.0 listing for Submission 2; ⚠️ Ron: WACK and upload, then Claude the rest of the submission and the add-on. **Readiness round 2026-12-01**: Learning Core 1.39.1, W.12 Print, W.13 the outcome map (BSC1085C/L, BSC1086C/L; the lecture-only guides requested), W.14 1280 × 720; the lab dissects the fetal pig (D5; pages planned); softwareplus.ai/anatomy with the free tools and what is in development (LP1–LP8, the Microscope, the fetal pig); 1.1.0 rebuilt by Ron after round 11. ⚠️ Ron: hand-test round 11, the reviewer. **Start with its `CLAUDE.md`.**
- **`GeneralChemistryPlus\`** — **GeneralChemistry+** (name reserved on the Microsoft Store by Ron, 2026-11-24): the ninth
  **PlusBook** — **General Chemistry I and II with their labs**, Florida's **CHM2045 / CHM2046** (the same courses as
  **CHM1045 / CHM1046**: the 1 or 2 is the year usually taken — Ron), as lecture + **L** lab or the combined **C** course
  (CHM1025 not included). Store identity `DeanEaglin.GeneralChemistry`, Store ID 9NL69VCNG1G1
  (https://apps.microsoft.com/detail/9NL69VCNG1G1); **free**. Outcomes and topics from the course guides at
  https://floridacourserepo.com/browse/chemistry/chm. **Why** (Ron, 2026-11-24): chemistry, college algebra and physics are the
  standard prerequisites of engineering programs, the ultimate goal; faculty feedback on subjects Ron does not teach is slow,
  so these books are worked **in parallel**; **Physics** follows once Ron recruits physics faculty to review. The subject's
  half: typing chemistry, **answers with units and significant figures**, Show my work (dimensional analysis, ICE tables),
  names and equations checked, a **molecule builder** (Lewis → 3D shape), a **virtual bench** and **My lab data** (pre- and
  post-lab, never in place of the real lab); examples lean to engineering. **Phase 0 (the plan) 2026-11-24**: `docs/PLAN.md`
  (D1–D15), `docs/LEARNING-PATH.md` (two Parts, 25 modules), `docs/DEVELOPMENT-PLAN.md`. Ron answered every question the same
  day: Part I first, **Module 6 Reactions in aqueous solution the pilot**, one chemistry reviewer (hopefully two) who teach the
  lab, significant-figure slips a warning only, trials alongside CollegeAlgebra+ and HumanAnatomy+ with the content after
  CollegeAlgebra+'s. Private repo `github.com/reaglin/GeneralChemistryPlus` (created 2026-11-26). **Phase 1 (the chemistry trial) built 2026-11-24** (`docs/CHEM-SPIKE.md`): its own engine reads
  and checks formulas, equations (exact balancing, net ionic, oxidation numbers), answers with units and significant figures, and
  Show my work (dimensional analysis, ICE tables, Hess's law; 48 recognised mistakes); instructor-marked check sets all agreed
  (223 formulas, 634 equations, 559 quantities, 35 net ionic); 12 templates, 1,852 problems with SymPy's answers checked by the
  engine; 389 tests; UX review fixed; ✅ Ron, 2026-11-25 ("Everything so far is good"). **1.0.0, the testers' release, prepared 2026-11-25** (Ron: a releasable version through the Store, unfinished modules "In Development"): the book's window from CollegeAlgebra+ with the chemistry workspace (Report this check for testers), the periodic table and chemistry reader, Start here 0.1–0.5, **Module 6 in full**, the other 24 modules In development; 423 tests; UX review fixed; `.msixupload` 69.4 MB (icon: a flask with the "+"); softwareplus.ai/chemistry with the testers' guide (/chemistry/testing/, unlinked). **Then all of Part I before the release** (Ron, 2026-11-25, after Module 6: *"This entire module is excellent … Bottom Line: Lets do all of Part I before release"*): written the same day — the Part I engine (names, configurations, Lewis/VSEPR, reaction types, empirical formulas, formula-of-inputs answers), Modules 1–12 in full, 10,276 problems, 678 tests, UX review fixed, `.msixupload` 70.3 MB, site and testers' guide updated; W.8–W.10 built there first (the model for every PlusBook). **1.0.0 submitted for certification 2026-11-25, public and free** (icon A); **1.0.0 live on the Microsoft Store 2026-11-26** (tagged `v1.0.0`; its softwareplus.ai page and home tile link to the Store). **Readiness round 2026-12-01**: Learning Core 1.39.1, the Print tab (W.12), the outcome map to CHM2045/2045C/2045L and CHM2046/2046C/2046L (W.13; CHM1045 and CHM1046 guides requested), every screen fits 1280 × 720 (W.14), the periodic table and nine calculators listed (D10), the guides' inconsistencies in `docs/FCR-GUIDE-NOTES.md`; softwareplus.ai/chemistry deployed; still to write: the virtual bench, My lab data, lab finals, the molecule builder. **2.0.0 prepared 2026-12-01** (`PLUSBOOK-2.0-PACKAGE.md`; replaces 1.1.0, never submitted): Learning Core 1.40.1, the PlusBook core changes, version 2.0.0; **Part II held back** (its add-on was never created, so the placeholder ID lists it in development as in 1.0.0, nothing to buy); `artifacts\store\GeneralChemistryPlus_2.0.0.0_x64_bundle.msixupload` 71.4 MB, the listing and ten screenshots; softwareplus.ai/chemistry says 2.0. ⚠️ Ron: WACK and upload; then Claude the rest of the submission; after it is live the Part II add-on ($14.99 durable) and 2.0.1 with its ID. **Start with its `CLAUDE.md`.**
- **`AccountingPlus\`** — **Accounting+** (Ron, 2026-11-25; name to reserve): a **PlusBook for business faculty**, a population the
  books had not reached, chosen with MusicTheory+ as demonstrations for the PlusBooks' road (Learning Core `TEXTBOOK-VISION.md` V4–V7;
  branded books' likeliest clients are business schools). **Principles of Financial Accounting (ACG2021)** as Part I and **Managerial
  (ACG2071)** as Part II; the subject's half: journal entries checked with named mistakes (debit/credit reversed, wrong account or
  period), T-accounts, the ledger and trial balance, adjusting and closing entries, statements built from the learner's own entries,
  three practice sets, generated problems as CollegeAlgebra+'s. OpenStax *Principles of Accounting* is CC BY-NC-SA: linked only. Not
  financial or tax advice. **Phase 0 (the plan) written 2026-11-25** (`docs/PLAN.md`, `LEARNING-PATH.md` (30 modules), `DEVELOPMENT-PLAN.md`
  with 15 questions; pilot Module 4 Adjusting entries). **Ron, 2026-11-25:** name reserved (identity `DeanEaglin.Accounting`, Store ID 9NX2R1K3GDM2, https://apps.microsoft.com/detail/9NX2R1K3GDM2); a reviewer he is recruiting; every question "yes to this plan"; start the engine trial; private repo `github.com/reaglin/AccountingPlus`. **The shell and the engine trial built 2026-11-25**: CollegeAlgebra+'s PlusBook window with an accounting workspace (the entry grid, Check my entry naming each mistake, faded examples, the Chart of accounts), Start here 0.1–0.4, Modules 1–30 In development; `Accounting.Core` (chart, ledger, T-accounts, trial balance, statements, the entry checker, seven templates, a 73-entry check set); UX review (4 major, 9 minor) fixed; 110 tests. ⚠️ Ron: hand-test round 1 (`manual-test\AccountingPlus.exe`). **The pilot built 2026-11-25** (Ron: "Work one at a time, produce a manual-test"; the two books take turns): Module 4 Adjusting entries in full with Module 3's 3.1–3.5, templates as content (19, 1,000 seeds each), the learner's entry posted (T-accounts, the worksheet, effects on the statements), 206-entry check set; UX and accuracy reviews fixed; 275 tests; ⚠️ Ron: hand-test round 2. MusicTheory+'s Module 11 pilot is built while Ron tests. **1.0.0 (Start here and Part I free; Part II · Managerial Accounting a $14.99 add-on) submitted for certification 2026-11-27; live on the Microsoft Store 2026-12-01** (Ron; tagged `v1.0.0`; its softwareplus.ai page and home tile link to the Store); ⚠️ Ron: submit the Part II add-on (9N4B3BJDM4XT) in Partner Center, then the teachers' promotional codes (its plan 6.7). **1.1.0 is the next version** (a feature release): the four free tools, W.13, and from the **readiness round 2026-12-01** Learning Core 1.39.1, **W.12 the Print tab** and **W.14 every screen at 1280 × 720** (UX review fixed); D4 accepted (the 8 W.13 gaps stay listed for the instructor; constrained resources, ACG2071 outcome 5, the first candidate for added content, its plan 8.1); softwareplus.ai/accounting lists the free tools and 1.1. ⚠️ Ron: hand-test round 13. **2.0.0 prepared 2026-12-01** (portfolio `PLUSBOOK-2.0-PACKAGE.md`: the planned 1.1.0 becomes 2.0.0; Learning Core 1.40.1 with the outcome table for the module's own Part (`parts` in its outcome map); the listing, What's new in 2.0, twelve screenshots (the Print tab and a free tool added); `artifacts\store\AccountingPlus_2.0.0.0_x64_bundle.msixupload`, 69.6 MB; softwareplus.ai/accounting says 2.0). **Part II sold**: add-on 9N4B3BJDM4XT, created 2026-11-27 but never submitted, goes in for certification with the 2.0 update. ⚠️ Ron: WACK and upload; then Claude the rest of the submission and the add-on (its plan 8.4–8.5). **Start with its `CLAUDE.md`.**
- **`MusicTheoryPlus\`** — **MusicTheory+** (Ron, 2026-11-25: "Music Theory as it is totally different than the ones we have"; name to
  reserve): a **PlusBook for arts faculty**, proving the format beyond STEM — **Music Theory I and II (MUT1111/1112)** with **aural skills
  (MUT1241/1242)** woven in. The subject's half: notes entered on a staff and played back, ear training (intervals, chords, cadences,
  dictation), Roman-numeral and figured-bass analysis checked, **four-part writing checked against the rules** (parallels, spacing,
  doubling — each a named mistake), rhythm tapping; sight-singing with pitch detection later. Engines proposed: notation drawn in WPF on
  the **Bravura** font (SIL OFL), **MeltySynth** + **NAudio** (MIT) with the **FluidR3** SoundFont (MIT), MusicXML, MIDI input. Open
  Music Theory is CC BY-SA: linked only; Bach chorales from public-domain editions. **Phase 0 (the plan) written 2026-11-25**
  (21 modules; pilot Module 11, four-part writing; 12 questions). **Ron, 2026-11-25:** name reserved (identity
  `DeanEaglin.MusicTheory`, Store ID 9P7CFSCB51T4, https://apps.microsoft.com/detail/9P7CFSCB51T4); a reviewer he is recruiting; every question
  "yes to this plan"; start the notation and audio trial; private repo `github.com/reaglin/MusicTheoryPlus`. **The shell and the notation and audio trial built 2026-11-25**: HumanAnatomy+'s window with a music workspace (the grand staff on Bravura, Play with the lit chord, Voices, Volume, Narrator reading the notes), Start here 0.1–0.3, Modules 1–21 In development; `Music.Core` with the part-writing checker naming each mistake; the book's own synthesized piano through NAudio (no SoundFont yet); UX review (6 major, 11 minor) fixed; 104 tests. ⚠️ Ron: hand-test round 1 (`manual-test\MusicTheoryPlus.exe`), question 13 answered: the simple piano for now (Ron, 2026-11-25). **All of Part I written 2026-11-25/26** (Modules 1–11, rounds 2–6 passed); **1.0.0 submitted for certification 2026-11-26** (icon A; public, discoverable, free, 3+); **1.0.0 live on the Microsoft Store 2026-11-26** (tagged `v1.0.0`; its softwareplus.ai page and home tile link to the Store). **Readiness round 2026-12-01**: the tax review cleared, so the held 1.1.0 (Part II, $14.99 add-on 9P3K73D129NC) is rebuilt with the four free tools and the microphone; Learning Core 1.39.1, W.12 Print, W.13 the course table (MUT1111/1112/1241/1242; no floridacourserepo guide yet, requested), W.14; the Tuner's privacy wording live; UX review fixed; sight-singing in development. **2.0.0 prepared 2026-12-01** (portfolio `PLUSBOOK-2.0-PACKAGE.md`: the held 1.1.0 becomes 2.0.0, never submitted; Part II sold through add-on 9P3K73D129NC; Learning Core 1.40.1 with the course table for the module's own Part; `artifacts\store\MusicTheoryPlus_2.0.0.0_x64_bundle.msixupload`, 70.3 MB, microphone declared; ten screenshots redrawn; softwareplus.ai/musictheory says 2.0); ⚠️ Ron: WACK and the upload into Submission 2, then Claude the rest of the submission and the add-on. **Start with its `CLAUDE.md`.**
- **`CollegeCalculusPlus\`** — **CollegeCalculus+** (Ron, 2026-11-27: "we can start on that product"; **name reserved in Partner Center by Ron, 2026-11-29**; identity `DeanEaglin.CollegeCalculus`, Store ID 9PFTFHW26HSX, https://apps.microsoft.com/detail/9PFTFHW26HSX): the
  next **PlusBook** on the engineering prerequisites road, built on CollegeAlgebra+'s math engine. **Part I · Limits, Derivatives and Integrals**
  (MAC2311, free; renamed by Ron 2026-11-28), **Part II · Integration and Series** (MAC2312), **Part III · Calculus in Several Variables** (MAC2313) and
  **Part IV · Differential Equations** (MAP2302, added 2026-11-27), each later Part a $14.99 add-on; about 40 modules; pilot Module 5
  (the chain rule). Phase 0 read; the work starts on the plan's recommended answers; private repo
  `github.com/reaglin/CollegeCalculusPlus`. A Part added later reaches learners as an ordinary update (`LearningCore\docs\PAID-PARTS.md`
  §8). **Parts I–III written by 2026-11-28** (Modules 1–30, each batch with calculus and UX reviews fixed; 3D views for Part III);
  **Part IV written 2026-11-29** (Modules 31–40, reviews fixed), so **all 40 modules are written**; Part II stays "in development" in
  1.0 until 1.1 ships its add-on (Ron, 2026-11-28). **Readiness round 2026-12-01** (Ron's D4, D6): Learning Core 1.39.1, W.12 the Print
  tab and W.14 every screen at 1280 × 720 built (UX review fixed); the recommended answers accepted; the book listed for MAC2311–2313, MAP2302
  **and MAC2281–2283** (their guides requested on floridacourserepo.com, waiting); reviewers the CollegeAlgebra+ math faculty with free codes;
  softwareplus.ai/collegecalculus current with a testers' guide and its privacy policy. ⚠️ Ron: hand-test rounds 4–15, send the testers' guide,
  confirm the book is ready. **2.0.0 prepared for the Store 2026-12-01** (`PLUSBOOK-2.0-PACKAGE.md`; the first release, from 0.1.0):
  Learning Core 1.40.1; Start here and Part I free, **Parts II–IV held back** as *in development* while their add-on IDs are placeholders
  (`HeldBackParts`); `packaging/` ported from Physics+; the icon **candidate A** (the integral sign with its "+", on burnt orange) until Ron
  chooses among A–C; nine screenshots; `docs/release/STORE-SUBMISSION.md`; `artifacts\store\CollegeCalculusPlus_2.0.0.0_x64_bundle.msixupload`
  (73.9 MB). ⚠️ Ron: WACK and upload, the icon, round 16; then Claude: the rest of the submission, then the add-ons (Parts II, III, IV,
  $14.99 each) once it is live. **Start with its `CLAUDE.md`.**
- **`PhysicsPlus\`** — **Physics+** (Ron, 2026-11-29; **reserved in Partner Center** the same day); identity `DeanEaglin.Physics`, Store ID 9P5W6WSV0PBG (https://apps.microsoft.com/detail/9P5W6WSV0PBG): the PlusBook for the last engineering
  prerequisite, four Parts with their labs (outcomes from https://floridacourserepo.com/browse/physics/phy): **Part I · Motion, Forces
  and Energy** (General Physics I, PHY1053/1053C, free), **Part II · Electricity, Magnetism, Light and the Atom** (PHY1054/1054C,
  $14.99 add-on), **Part III · Mechanics with Calculus** (PHY2048/2048C, free), **Part IV · Electricity, Magnetism and Light with
  Calculus** (PHY2049/2049C, $14.99 add-on); **Part V · Modern Physics** (PHY3101) added after the first publication as a paid add-on (Ron, 2026-11-29; its guide being prepared; modules from 81 — the book leaves numbering gaps between Parts for modules added later, a rule for every upcoming book). How a published PlusBook grows as requirements shift: `LearningCore\docs\GROWING-A-PLUSBOOK.md`. The calculus Parts are their own modules sharing every machine. The subject's half:
  answers with units (GeneralChemistry+'s quantity checker), symbolic answers with a dimension check, vectors, **free-body diagrams**
  checked, deterministic simulations ("predict, then see"), a circuit builder, an optics bench, fields in 2D/3D, the lab bench and My
  lab data. Proposed: GeneralChemistry+'s quantity checker and bench and CollegeAlgebra+'s math move into Learning Core packages first;
  pilot Module 6 (Applying Newton's laws); release Part I → III → II → IV. **Phase 0 (the plan) written 2026-11-29**
  (`docs/PLAN.md` D1–D15, `LEARNING-PATH.md` 68 modules, `DEVELOPMENT-PLAN.md` with 10 questions); Ron answered the same day: **two physics professors
  review**; the two levels, shared engines first, the Module 6 pilot and the release order agreed; Part V **not listed in the book before the
  update that brings it** (the test of how a new Part is received; Learning Core 1.13.0 built *What's new in this version* for it); private repo
  `github.com/reaglin/PhysicsPlus`. **Phase 1** (Learning Core 1.15–1.17: `Eaglin.Learning.Quantities`, `.Mathematics` (+ Checking, Graphing, Graphing.Wpf), `.Bench`) and **phase 2** (the physics trial: answers in symbols with units first, vectors, free-body diagrams, Show my work, 2,600 problems with SymPy agreeing, check sets; UX review fixed) built 2026-11-29. **The book's window, Start here and Module 6 (the pilot) built the same day** (Learning Core 1.18.0; unit converter and vector calculator Tools; a UX review and a physics instructor's review all fixed; 4,200 problems; 160 tests). ⚠️ Ron: **book round 1** (`manual-test\PhysicsPlus.exe`, `docs/MANUAL-TESTING.md`), the trial round, the six rulings (`docs/REVIEW-LIST.md` item 7); ask the professors about the lab. **1.0.0 prepared 2026-11-30** (Start here, Parts I and III free; Parts II and IV in development; Part V unlisted); the lab bench with every Part's labs (batches L1–L5, the circuit labs on the Learning Core's circuit bench), Your course and five more Tools built 2026-11-30/12-01 for the next version. **Readiness round 2026-12-01**: Learning Core 1.40.1 (the core's Print tab and outcome tables), W.1–W.14 checked in the code, R134–R250 accepted (D4), UX review fixed, softwareplus.ai/physics updated; the 1.0.0 package untouched; ⚠️ Ron: book round 29. **2.0.0 prepared 2026-12-01, the first release** (Ron: the 2.x.x.x for the core changes; 1.0.0 never submitted): everything above for Parts I and III, Parts II and IV held back, Part V unlisted; `artifacts\store\PhysicsPlus_2.0.0.0_x64_bundle.msixupload` (80.9 MB); softwareplus.ai/physics says 2.0; ⚠️ Ron: WACK and upload; then Claude the rest of the submission; the add-ons Part II and Part IV ($14.99) once it is live (plan P2.1–P2.7). **Start with its `CLAUDE.md`.**
- **`CircuitsPlus\`** — **Circuits+** (Ron, 2026-11-29; **name reserved in Partner Center**); identity `DeanEaglin.Circuits`, Store ID 9P586RKRC9TC
  (https://apps.microsoft.com/detail/9P586RKRC9TC): the PlusBook for circuits (https://floridacourserepo.com/browse/engineering_technolo/eet) and the first
  for **technicians**: **Part I · DC Circuits** (EET1011, EET1015/1015C, free), **Part II · AC Circuits** (EET1021/1021C, free), **Part III ·
  Electrical Systems for Engineers** (EGN3373/3373C, $14.99 add-on); more circuits courses after publication on demand (from Module 61). The
  subject's half: a circuit bench (schematic and breadboard, the book's own solver, DMM, supply, generator and oscilloscope), troubleshooting,
  phasors, Show my work; the solver proposed as a shared Learning Core package Physics+'s Parts II and IV use. **Phase 0 (the plan) written
  2026-11-29** (`docs/PLAN.md`, `LEARNING-PATH.md` 48 modules, `DEVELOPMENT-PLAN.md` with questions; pilot Module 7 Series-parallel); Ron answered every
  question the same day (as proposed; reviewers Ali for all Parts and Rafael for Parts I–II). **Phase 1 built 2026-11-29**: the shared
  circuit engine `Eaglin.Learning.Circuits` in Learning Core 1.26.0 (300 random circuits agree with SymPy); Physics+ plan 9.1 moves to it. **Phase 2 built 2026-11-30**: the circuits trial (`src/Circuits.Core`, `tools/CircuitsTrial`): Show my work for circuits (each line checked as true in the circuit, recognised mistakes named, later lines marked as following from them), answers as technicians type them (4k7, 3.3 mA, 7.07 Vrms), colour codes, reading a schematic, phasors; 2,200 generated problems whose SymPy answers the solver agrees with; UX review fixed; 79 tests. ⚠️ Ron: trial round 1 (`manual-test\trials\CircuitsTrial.exe`). **Phase 3 built 2026-11-30**: the circuit bench, staged in Circuits+ as `Learning.Circuits.Bench` and `.Wpf` (to the Learning Core after Ron's round, so it is not a Learning Core release while other sessions bump it; `docs/ENGINE-SYNC.md`): schematic editor (mouse and keyboard), breadboard in step, supply with current limit (CV/CC), multimeter wired as placed (loading, fuses, a lead lifted to measure current), troubleshooting against half-split; UX review fixed; 106 tests. ⚠️ Ron: bench round 1 (`manual-test\bench\BenchTrial.exe`). **Phase 4 built 2026-11-30**: the book's window `src/Circuits.App` (Physics+'s PlusBook window with the circuits workspace: values, phasors, Show my work, color codes, reading a schematic, measuring on the bench and finding a fault; View ▸ Your course for Lecture / Lab / Combined; Part III the $14.99 add-on; Tools: the bench, the color code, Ohm's law, the unit converter), Start here 0.1–0.6 with electrical safety, every module listed in development; UX review fixed; 174 tests. ⚠️ Ron: book round 1 (`manual-test\CircuitsPlus.exe`). **Phase 5 (the Module 7 pilot) and phase 6.1 (Modules 1–6) written 2026-11-30**: Module 7 in full (nine lessons, three Lab items on the bench with real-lab pages, the module check), then Modules 1–6 to its pattern by three writers; UX and circuits-accuracy reviews fixed; 186 tests. ⚠️ Ron: book rounds 2 and 3 (the Learning Core stays as it is, Ron 2026-11-30). **Phase 6.2 written 2026-11-30**: Modules 8–14 (11–13 optional modules) and the Part I lab final (Module 20) by four writers; the bench meter gains 600 µA and 6 mA ranges; UX and two accuracy reviews fixed; 190 tests; ⚠️ Ron: book round 4. **The bench moved to Learning Core 1.38.0 (2026-12-01)** for Physics+'s circuit labs. **Readiness round 2026-12-01** (release with Part I written, Parts II–III as updates): defaults accepted, W.12 Print built on Learning Core 1.39.0, **softwareplus.ai/circuits live**; 169 tests; ⚠️ Ron: book round 5. **2.0.0 prepared 2026-12-01, the first release** (Ron: the 2.x.x.x for the core changes; never published, 0.1.0 before): Learning Core 1.40.1 (the module page's outcome table is the Part's), `packaging/` ported from Physics+, the listing and nine screenshots; Start here and Part I free, Part II free and in development, Part III held back (placeholder add-on ID); `artifacts\store\CircuitsPlus_2.0.0.0_x64_bundle.msixupload` (72.2 MB; read back `DeanEaglin.Circuits` 2.0.0.0); 170 tests; softwareplus.ai/circuits says 2.0; ⚠️ Ron: book round 6, WACK and upload; then Claude the rest of the submission; the add-on Part III ($14.99) once it is live (plan P2.1–P2.7). Private repo `github.com/reaglin/CircuitsPlus`. **Start with its `CLAUDE.md`.**
- **`InstrumentationPlus\`** — **Instrumentation+** (Ron, 2026-11-30; reserved, identity `DeanEaglin.Instrumentation`, Store ID
  9P3KRN41SP7V, https://apps.microsoft.com/detail/9P3KRN41SP7V; **free**): the first book of the **manufacturing series** (then
  FluidMechanics+ and QualityAssurance+). **Three Parts**: I · Metrology and Measurement (ETM1010C, 16 schools; ETS4502C for depth),
  II · Instrumentation (ETS1520C, ETS4538/L), III · Process Control (ETS1535C, ETS2535C); guides in `docs/sources/`. The measurement
  side of SPC (uncertainty, gauge R&R, an introduction to control charts and Cp/Cpk) is here, full SPC in QualityAssurance+; PLC
  programming stays in PLC+. Pilot: Module 8, calipers and micrometers on drawn instruments with misreadings named. **Phase 0 (the
  plan) written 2026-11-30**; Ron answered every question (accuracy before coverage; the 10:1 rule on the ± figure; run rules
  introduced here). **Part I written 2026-11-30/12-01** (Modules 1–20: 146 items, 878 questions, 32 problem sets; every batch with two
  accuracy reviews and a UX review; drawn calipers, micrometers, indicators and height gauges with misreadings named; My lab data).
  **Readiness round 2026-12-01**: Learning Core 1.39.1 with the Print tab (W.12), W.8–W.14 in the code, Parts II–III shown in
  development (D3), every recorded default accepted (D4), icon candidates (a caliper closed on the "+"; A steel blue in use),
  **softwareplus.ai/instrumentation live** (page, help, privacy); its UX review fixed, with Ask the AI (optional) on (question 14) and Learning Core 1.39.1; 212 tests. ⚠️ Ron: book round 6, the icon choice; no Store package
  yet. Then Parts II (21–38, 40) and III (41–55, 60) are written and ship as updates. Private repo
  `github.com/reaglin/InstrumentationPlus`. **2.0.0 prepared for the Store 2026-12-01** (the first release, numbered 2.0.0 for the core changes): Start here and Part I written, Parts II–III in development, **free in full, no add-ons**; Learning Core 1.40.1; icon A (steel blue, a caliper on an amber "+"); `packaging/` ported from Physics+; ten screenshots; `.msixupload` 71.8 MB, family name checked; softwareplus.ai/instrumentation says 2.0, with a sources page and a faculty testers' guide (/instrumentation/testing/, unlinked); ⚠️ Ron: WACK and upload, then Claude the rest of the submission. **Start with its `CLAUDE.md`.**
- **Upcoming PlusBooks, after the current projects** (Ron, 2026-11-29; all **fully free**, topics and outcomes from the floridacourserepo.com
  guides, each as topic-complete as possible; the courses listed are those with several offerings in Florida): **Instrumentation+** (started 2026-11-30, above); **FluidMechanics+** (ETM2310, ETM2314C, ETM2315, ETM3311, ETM3312, ETM4331; how they
  split into Parts still to decide); **QualityAssurance+** (ETI1110, ETI1110C). FluidMechanics+ and QualityAssurance+ not started: no names reserved, no repos.
  **Updated 2026-12-02 (Ron): the manufacturing support sequence**, supporting Florida's ASET robotics, automation and mechatronics
  programs and certificates; **every book or Part of it free**; names reserved: **Robotics+** (first, below), **Mechatronics+**,
  **IndustrialAutomation+**, **Microcontrollers+**, **ManufacturingFundamentals+**, **EngineeringQuality+** (QualityAssurance+
  renamed: ETI/EIN/ESI quality courses; survey in `EngineeringQualityPlus\docs\sources\COURSE-SURVEY.md`, plan after Ron's guides)
  and **FluidMechanics+** (owns hydraulics and pneumatics). Guide requests for all of them: `MANUFACTURING-GUIDE-REQUESTS.md`.
  **ArtificialIntelligence+** (Ron, 2026-12-08): a PlusBook **in the queue**; Ron provides its guidelines later. Nothing started:
  no name reserved, no repo, no plan until his guidelines arrive.
- **`RoboticsPlus\`** — **Robotics+** (Ron, 2026-12-02; identity `DeanEaglin.Robotics`, Store ID 9MWB1TX4NMVJ,
  https://apps.microsoft.com/detail/9MWB1TX4NMVJ; **free**): the **robotics-specific** courses only (Ron) — **Part I · Fundamentals
  of Robotics** (ETS1603C, 9 colleges; ETS1603, ETS2540C), **Part II · Industrial Robot Applications** (ETS2604/2604C/2604L,
  ETS2606C, ETS1633C), **Part III · Robot Platforms, Sensing and Simulation** (ETS2676, the Robotics and Simulation CCC 07–08); more
  Parts may come. A 3D robot cell with a teach pendant, programs in a **vendor-neutral** language (DSC's lab is mostly UR) checked
  by running them; the small robot in a **C-like language with a Python version in a note block**; **all three Parts before 1.0**;
  safety review on every batch; reviewers Sam Ajlani and Wayne Sharp expected. **Phase 0 (the plan) 2026-12-02**, Ron answered all
  ten questions the same day; private repo `github.com/reaglin/RoboticsPlus`. Ron approved the topic list. **Phases 1–2 built 2026-12-02**: the robot cell trial (a 3D cell, the neutral language, a checker that runs programs in the cell, in T1 and in hidden tests, the pendant, the two-link calculator, the makers' styles) and the book's window from Instrumentation+ with the program bench, Start here 0.1–0.6 and three Tools; 161 tests; UX review fixed. ⚠️ Ron: trial round 1 and book round 1 (`manual-test\RoboticsPlus.exe`). **Phase 3, the Module 9 pilot, written 2026-12-02** (eight lessons, two labs, the module check, ten programs checked in the cell, the outcome map W.13, the writers' brief; robotics/safety and UX reviews fixed); ⚠️ Ron: book round 2. **Batch 4.1 (Modules 1–8) written and reviewed 2026-12-02** (75 items, 9 labs, 7 programs; safety, accuracy and UX reviews fixed); ⚠️ Ron: book round 3. **Batch 4.2 (Modules 10–18) written and reviewed 2026-12-02** (72 items, 5 Lab items, 16 programs in three cells; safety, two accuracy and a UX review fixed, `docs/ux-reviews/2026-12-02-batch-4.2.md`) with Tool T.5 (cycle time and payback); 150 + 19 tests. ⚠️ Ron: book round 4 and question 11 (Module 18 required for ETS2540C 11?). **Module 20, the Part I lab final, written and reviewed 2026-12-02** (six Lab items, the final cell, five programs; the checker's partClamped requirement; safety, accuracy and UX reviews fixed, `docs/ux-reviews/2026-12-02-module-20.md`), so **Part I is written**; 151 + 19 tests. ⚠️ Ron: book round 5. **Part II (Modules 21–38) written and reviewed 2026-12-02** by six writers (Ron: "Continue with part II; I will do a review of all modules in one sitting"; Module 18 required, his question 11): 18 modules (27, 37, 38 optional), ETS2604C, ETS2604L, ETS2606C and ETS1633C in the outcome map, Tool T.3 (frame and transform calculator); five safety-and-accuracy reviews and two UX reviews fixed (`docs/ux-reviews/2026-12-02-batch-5.1.md`); 152 + 19 + 5 tests. ⚠️ Ron: book round 6 (all of Part II). **Module 40, the Part II lab final, written and reviewed 2026-12-02** (six Lab items, the capstone cell with a PLC-run station; `docs/ux-reviews/2026-12-02-module-40.md`), so **Part II is written**; ⚠️ Ron: book round 7. **The small-robot engine `Robotics.Mobile` built 2026-12-02** (plan 6.1: the C-like language, the 2D robot and arenas, checking; 119 tests). **Its window and Part III built, written and reviewed 2026-12-02**: Modules 41–53 (the small robot: build, motors, encoders, IR and ultrasonic, programs, serial data, P/I/D control, autonomous behaviors; simulation, kinematic models, 3D graphics and VR and simulators and ROS 2, 52–53 optional) and Module 60, the Part III lab final, so **all three Parts are written** (52 modules, 369 outcomes, untaught 0); the engine grew stopsOnContact (with a contact-speed limit), waitsBeforeMoving, itemIn depth, hints and "Did you mean"; Ron's questions 12–15 answered (programs start at once; CCC 08.05/07/08 partly met by the optional Module 52); ⚠️ Ron: book rounds 8–10 (`manual-test\RoboticsPlus.exe`). Ron chose icon A, ran WACK and uploaded; **1.0.0 submitted for certification 2026-12-03** (forms by Claude, the IARC box and Submit by Ron). Next: go-live (`apps.json`, the Store link and home tile, tag `v1.0.0`); the splash screen (W.15, the model) for the next version. **Start with its `CLAUDE.md`.**
- **`ManufacturingFundamentalsPlus\`** — **ManufacturingFundamentals+** (Ron, 2026-12-03: "we should select books that other books might
  have a reliance on. I liked the idea of a book that covered the manufacturing fundamentals"; reserved, identity
  `DeanEaglin.ManufacturingFundamentals`, Store ID 9NN34QWB8ZK9, https://apps.microsoft.com/detail/9NN34QWB8ZK9; **free**): the book the
  manufacturing series leans on for general safety, prints and processes. **Four Parts**: I · Workplace Safety (ETI1701, 21 colleges, the most
  offered course in the series; Modules 1–19, final 20), II · Prints, CAD and 3D Models (ETD1320/C, ETD2320/C, ETD2364C, EGN1110C/1111C;
  21–39, final 40), III · Materials and Manufacturing Processes (ETI1420/C, ETI2411/C; 41–55, final 60), **IV · Additive Manufacturing**
  (Ron: "Additive in its own part"; ETD2371/C; 61–79, final 80); 72 modules, 12 optional. Benches: drawn workplaces with hazards cited to
  29 CFR 1910, a lockout bench, a drawing viewer computed from 3D models, the book's own sketcher with DXF/STL import (no CAD vendor
  lock-in), one G-code engine for CNC and printers, a teaching slicer. Pilot **Module 6, Lockout/tagout**. **Phase 0 (the plan) 2026-12-03**,
  28 guides in `docs/sources/`; Ron answered the twelve questions the same day (his defaults but 1, 9, 10): all four Parts before 1.0, a
  safety review on every batch, reviewers each review several Parts (⚠️ Ron: their names, plan 0.7). Private repo
  `github.com/reaglin/ManufacturingFundamentalsPlus`. **Part V · Areas of Manufacturing** after the first publication (Ron, 2026-12-03: an overview of the requirements of each field —
  aerospace, semiconductor, medical, …; Modules 81–100, free; plan phase 9). **Phase 1 (the engine trial) built 2026-12-03**: the lockout bench (five machines, 22 named mistakes cited to 1910.147), the plant walk (hazards cited to 29 CFR 1910), the drawing engine (views from CSG solids, sections, isometric, dimensions and tolerance stacks) and the reading check; 248 tests; UX review fixed; ⚠️ Ron: trial round 1 (`manual-test\trials\MfTrial.exe`). **Phase 2 (the window) built 2026-12-03** on Learning Core 1.40.2: the PlusBook window with the lockout, plant-walk, reading and drawing benches, Start here 0.1–0.6, all four Parts listed in development, six free Tools, the splash with logo B; UX review fixed; 310 tests; ⚠️ Ron: book round 1 (`manual-test\ManufacturingFundamentalsPlus.exe`). Reviewers Sam Ajlani, Wayne Sharp and Shirley Dobbins being recruited; the safety questions with a safety instructor. **Phase 3, the Module 6 pilot (Lockout/tagout), written 2026-12-03**: 11 items, 10 bench exercises, 30 questions, two Lab items (the learner writes the procedure for a lab machine; a trainer locked out under the instructor), the outcome map (ETI1701 and the other safety guides), `docs/WRITERS-BRIEF.md`; safety-and-accuracy and UX reviews fixed; 338 tests; ⚠️ Ron: book round 2, the outcome map, Module 6 to the safety instructor. **Batch 4.1 (Modules 1–5) written and reviewed 2026-12-03**, with the where-met marks on every guide outcome (W.13b, the first book), the Feedback tab (W.16, the first book), the glossary index in the background; 341 tests; ⚠️ Ron: book round 3. **All of Part I written and reviewed 2026-12-03** (batches 4.2–4.3, Modules 7–19, and Module 20 the lab final; a safety-and-accuracy review per module, a UX review per batch; 153 outcomes, untaught 0); Ron's own master course descriptions (ETD2371, ETD2372, ETI1411; ETI2122 to EngineeringQuality+) mapped, Part IV widened, Part III gains Modules 56–57; 345 tests; ⚠️ Ron: book rounds 4–6. **All of Part II · Prints, CAD and 3D Models written and reviewed 2026-12-03** (Modules 21–39 and the lab final 40: reading drawings, the book's own sketcher checked by geometry, DXF/STL import, the feature bench; an accuracy review per module by a drafting/CAD instructor agent, a UX review per batch); Ron's Part I answers applied (flashpoint); 601 tests; ⚠️ Ron: book rounds 7–11. **Part III Modules 41–57 written and reviewed 2026-12-08** (batches 6.3a–6.3c: a safety-and-accuracy review per module, a UX review per batch; outcomes 516, untaught 0). Ron, 2026-12-08: all of Parts III and IV written, then the move to Learning Core 3.x before 1.0, then one test of everything. **Module 60 and all of Part IV (Modules 61–79 and the lab final 80) written and reviewed 2026-12-08**, with the teaching slicer (STL/3MF, mesh checks, printer G-code read back), so **all four Parts are written** (outcomes 740, untaught 0; 787 tests). **On Learning Core 3.1.1 2026-12-08** (plan 8.0a–b; the core's fixes on its branch `mf-core-3.1.1`): the core's shared window parts, the result line MF1 and `.mfprogress` files, and **the strict release gate at 0** (every module ready, a check question for every outcome; 800 tests). ⚠️ Ron: book round 21 and the one test of everything (rounds 12–20, the slicer round), then the 3.0.0.0 package.
  **Start with its `CLAUDE.md`.**
- **`TinnitusPlus\`** — **Tinnitus+** (Ron, 2026-11-11; renamed from tinnitusStop the same day; claim: may help, no guarantee): Ron's tinnitus experiment.
  Part 1 finds the ringing's frequency (move a tone until it matches; several per profile); part 2 plays tones
  close to it **on the cochlea** (range, gap and spacing in mm along the inner ear, Greenwood map — Ron: near means
  next to the ringing nerves, not near in Hz) **skipping a gap around each frequency**, in patterns to experiment with (scale up/down, up and down,
  random, shuffle, random walk), with a session log and before/after ratings. WPF/.NET 10 + NAudio; everything
  but sound output and screens is in a plain `net10.0` Core so it can become a **phone app (MAUI)** if it works.
  Hearing safety first (volume cap, no clicks, Esc stops); claim: may help, no guarantee. **Started and phases 0–2
  built 2026-11-11**; the same day: spacing along the cochlea, the distances (nearest, farthest, spacing) set by the
  person and logged, 1-cent buttons, octave coverage (tones also around the octave above/below, those pitches skipped too), the saved frequencies played together in step 1 (ringing is often several sounds), leaving step 1 stops its tone; starting settings from Ron's trial (nearest 0.5 mm, farthest 2 mm, both octaves, 500 ms tones, 10 ms silence, random) and a Help tab with the research cited; 59 tests; ⚠️ Ron's hand-tests (`docs/MANUAL-TESTING.md`) and open questions (which experiments next; nearest tone exactly 0.5 mm).
  **Store 1.0.0 prepared 2026-11-11** (Ron: it worked well for him): identity `DeanEaglin.Tinnitus`, Store ID 9MSS05P2SCQC
  (https://apps.microsoft.com/detail/9MSS05P2SCQC); icon an ear with a "+" on teal; `.msixupload` built; softwareplus.ai/tinnitus/ and its privacy page live;
  ⚠️ Ron: release hand-test, WACK, submit (`docs/release/STORE_SUBMISSION.md`). Private repo https://github.com/reaglin/TinnitusPlus. **Start with its `CLAUDE.md`.**
- **BMPFast** (`reaglin\BMPTrains`, solution `BMPFast.sln`) — Ron's **commercial** stormwater-permitting
  program (WinForms, .NET 4.8): Best Management Practices to meet the Florida Assessment of
  Stormwater Treatment, from the BMPTrains (FDOT) team. Sold at **https://bmpfast.com** ($500 single-user
  year license with course and certification), not on the Microsoft Store. Its page on SoftwarePlus.ai
  is `site/bmpfast/` (added 2026-10-01).
- **`BMPFast_2\`** — **BMPFast Version 2**: WPF/.NET 10 rebuild of BMPFast with SMADA10's interface
  (tree: General Site Information → Catchments → Treatments, Catchment Routings, Calculators; tabs Entry,
  Plots, Report, Help). Any number of treatments of one type per catchment; several routings compared
  side by side. Engine ported as a copy of v1's (parity tests on v1's projects; later v1 fixes logged in
  `docs/V1-SYNC.md`); opens `.bmpt`, saves `.bmpf`; same bmpfast.com license keys as v1, sold at bmpfast.com and also listed free on the Microsoft Store (users buy licenses, not the software). Users choose the calculation method wherever there is more than one; v1's unfinished features are finished here (phase 11). Repo
  `github.com/reaglin/BMPFast_V2` (private). **Planned 2026-10-17** — `docs/DEVELOPMENT-PLAN.md`,
  phases 0–12. **Release candidate 2.0.2** (tagged `v2.0.2`) sent to the testers 2026-10-21; the reviewers' approval turns a
  candidate into the commercial release, **target mid-November 2026**; significant changes make the next candidate (2.0.3, …).
  **Named BMPFast Plus on the Microsoft Store** (identity `DeanEaglin.BMPFastPlus`, Store ID 9N19ZF13ML3X): **2.0.3 submitted
  for certification 2026-10-29** (WACK PASS 23/24; packaging ported from TrafficLab+; privacy `softwareplus.ai/bmpfast/privacy/`;
  release docs in `docs/release/`). **2.0.7 live on the Microsoft Store 2026-12-01** (tagged `v2.0.7`; Help ▸ Features with
  softwareplus.ai/bmpfast/features/, Help ▸ Send feedback). **Start with its `CLAUDE.md`.**

## The website: SoftwarePlus.ai

- **`SoftwarePlus\`** — **https://softwareplus.ai**, the home of the Store programs (domain
  registered by Ron 2026-09-30; repo `github.com/reaglin/SoftwarePlus`, private). Plain static HTML: a home page for the family and **one folder per
  program** (`site/gamify/`, `site/coursebuilder/`, …) that grows into that program's own site.
  Served by Nginx on **its own Bluehost VPS** (self-managed NVMe 4, Ubuntu 26.04 LTS), bought
  2026-09-30: `server1.softwareplus.ai`, `50.6.227.129`, HTTPS by Let's Encrypt; `.\deploy.ps1`
  publishes. **Live since 2026-09-30** (setup guide: `docs/SERVER-SETUP.md`). Has an **Other
  projects** section (Android apps, websites) and BMPFast since 2026-10-01. When a program gets a new version, name, icon or screenshots,
  update its page there too. **Start with its `CLAUDE.md`.**
- **SoftwarePlus.ai is the central home for help and information for every program on its home page**
  (Ron, 2026-10-21: *"I am centralizing help for all the applications on this site."*). Many sessions, for
  many programs, publish to it — so deploys are controlled in one place:
  - **Before every deploy, check:** `.\deploy.ps1 -Status` (in `SoftwarePlus\`) shows the deploy running now and
    the requests waiting. Say so in the session if another one is running.
  - **A program's changes publish only its own folder:** `.\deploy.ps1 -Only <folder> -Reason "…"` (Ron, 2026-10-31: *"The
    deploy for each of the software products should not interfere with the other software subdirectories"*). Every deploy
    sends only the files that changed (checksums against the server), so it takes seconds; `-Check` lists what would go.
  - **Publish only with `SoftwarePlus\deploy.ps1`** (add `-Reason "<program>: what changed"`). It is the controller
    (Ron: *"An agent should control all the deploys and it should manage for all applications that use the site"*):
    every call joins one queue, one deploy runs at a time, the requests waiting are covered together by the next
    run, and each run has its own server folder and a server lock, so no deploy can wipe or overlap another.
    Run it in the background and wait for its result; a queued call can take a while.
  - **Never** copy to the server by hand (scp, rsync, ssh to `/var/www/softwareplus`), never stop, kill or restart
    another session's deploy, and never run the old `/tmp/softwareplus-deploy` steps. If a deploy fails, read its log
    (the path is in the error; all are in `%LOCALAPPDATA%\SoftwarePlus\deploy\runs\`) and tell Ron before trying again.
- **Privacy policies live on SoftwarePlus.ai** (decided 2026-09-30; **all ten copied 2026-10-01**,
  word for word, Windows programs and Android apps alike): `softwareplus.ai/<program>/privacy/` and
  `softwareplus.ai/projects/<app>/privacy/`. **Edit them there.** With each program's next release
  its Store or Play listing's privacy URL moves to the new address, and Ron then removes the page from
  PunchMonkeyServer, preferably as a redirect, since older installs and listings link to it. Until
  then both show the same text. Tracked in `SoftwarePlus\docs\DEVELOPMENT-PLAN.md`, phase 3.
- **Every Store release updates SoftwarePlus.ai** (decided 2026-09-30). Ron: *"Each publish of a
  software will also be accompanied by updates to the softwareplus.ai web site."* A release is
  not finished until the program's page matches it: name, version, price, Store link, features,
  screenshots, privacy if it moves, release notes, then `.\deploy.ps1`. The steps are in
  `SoftwarePlus\CLAUDE.md`, and each release is logged in its plan's phase 5. The Store's own list
  of what is published:
  https://apps.microsoft.com/search/publisher?name=Dean+Eaglin&hl=en-US&gl=US
- **Other Projects on SoftwarePlus.ai** (decided 2026-09-30): the Android apps (PunchMonkey,
  EasyPeasyGPX, Any6, NaViViewer, later AppOpenerAndTimer) and the websites (PunchMonkeyServer,
  Florida Course Repository at floridacourserepo.com) each get a page under `site/projects/`,
  linked from the home page's Other Projects section. A release of any of them updates its page
  too (`SoftwarePlus\docs\DEVELOPMENT-PLAN.md`, phase 6).
- **Classes on SoftwarePlus.ai** (2026-10-01): `softwareplus.ai/classes/` lists Ron's class websites —
  CourseBuilder+ courses on GitHub Pages at `https://reaglin.github.io/<COURSE>/`: EGN3214, EGN3443,
  COP3530, COP4708, COP4813, CEN3722. A new class is one more entry (plan phase 7).
- **Each program's folder covers every feature** (decided 2026-09-30): a summary page, feature
  pages and live examples. Ron's examples: Gamify+ shows all its built-in games, playable;
  CourseBuilder+ shows a course it built, with each type of content. These are added as each
  program is worked on (`SoftwarePlus\docs\DEVELOPMENT-PLAN.md`, phase 4).

## Shared libraries

- **`AiManager\`** — **the one AI layer for every AI-enabled app** (decided 2026-09-12; **1.9.0, 2026-11-06: 44.1 kHz speech and exact pronunciations (IPA)**; 1.8.0 the same day spoke — Google text-to-speech with an API key or service account, a voice chooser; 1.7.0 made pictures —
  OpenAI, Gemini or xAI, chosen in AI Settings ▸ Provider for pictures): a
  `Eaglin.AiManager` class library (net10.0, providers Claude/Gemini/OpenAI/Mistral/xAI,
  DPAPI key store in `Documents\AiManager\`, activity log, usage ledger, prompt templates,
  model catalog), WPF and WinForms settings/dashboard packages, and a standalone AI Manager
  exe with a usage dashboard. Distributed as versioned NuGet packages from the local feed
  `C:\nuget-local` (`build\pack.ps1`). Consumers in order: AuthorPlus (first; deletes its
  `AuthorPlus.AI` copy), EasyPeasyRetirement, PreseMaker, CIATLE (`CIATLE.AICore` retired).
  Until an app has migrated, its own AI layer stands. **Start with its `CLAUDE.md` and
  `docs/PLAN.md`.**

- **`CourseProject\`** — **`Eaglin.CourseProject`, the course project shared by Accessibility+ and Alignment+** (partner
  programs; 1.0.0 built 2026-11-20, Alignment+ plan phase 1): the cartridge reader (moved out of Accessibility+),
  `course-project.json` in each project folder, where projects are (Accessibility+'s folder or `Documents\Course Projects`),
  finding projects, and the page store — one `{export}_fixed` copy of each page that either program changes, never
  overwriting the other's change. Projects live in Documents because a Store program's AppData is private to it.
  Packed to `C:
uget-local` by `build\pack.ps1`; private repo `github.com/reaglin/CourseProject`. Users: Alignment+
  (from its first build), Accessibility+ (its next release, plan P.1). **The course family** (Ron, 2026-11-22): CourseBuilder+, Accessibility+ and
  Alignment+ working together, each keeping its own job — CourseBuilder+ makes a project from its course (*Improve this course*),
  the partners open it, the changes come back into CourseBuilder+; one plan in `CourseProject\docs\DEVELOPMENT-PLAN.md`
  (phase 0 ✅: Ron answered the six questions 2026-11-22 — changes back into CourseBuilder+, its outcomes used and returned, its light checks suggest the partners, the same projects-folder question, Accessibility+ and Alignment+ first, then CourseBuilder+), with a phase "The course family" in each program's plan. **Phase 1 built 2026-11-22: `Eaglin.CourseProject` and the new `Eaglin.CourseProject.Windows` 1.1.0** in `C:
uget-local` (the partner list and its words, links that open a project in a partner, the project's source, summaries, a new export brought in without losing changes; 49 tests); ⚠️ Ron: read the programs' one-line descriptions in that plan. **Phase 2 built 2026-11-22 (Accessibility+ joins):** on the package (1.1.3), every page change through the shared page store (a change another program made meanwhile is never lost), course-project.json and its summary, partners' projects in its list, the `accessibilityplus:` link, Help ▸ Partner programs, *Bring these changes into CourseBuilder+*; 266 tests, UX review fixed; ⚠️ Ron: Accessibility+ hand-test 19 (`manual-test\AccessibilityPlus.exe`). **Phase 3 built 2026-11-22 (Alignment+ joins):** package 1.1.4 (`course-outcomes.json`), the course project file both ways (checked with each program's real code), the `alignmentplus:` link, Partner programs tab and window, CourseBuilder+'s outcomes used and its changes sent back; 107 tests, UX review fixed; ⚠️ Ron: Alignment+ hand-test 4. **Phase 4 built 2026-11-22 (CourseBuilder+):** ✨ Improve this course… (the course into a course project, with each page's course item and its outcomes for Alignment+; brought up to date later, keeping the partners' changes), a Partner programs row in Course Status and a Partner programs button, About, the `coursebuilderplus:` link; package 1.1.5; 1,142 tests; UX review fixed; ⚠️ Ron: CourseBuilder+ hand-test 19. **Phase 5 built 2026-11-22 (the changes back into CourseBuilder+):** ↩ Bring back the changes — each partner change before and after with why, brought in only when ticked (a copy kept; a page changed here too asks first; pages CourseBuilder+ makes are copied by hand), outcomes from Alignment+ brought in or turned down; a page keeps its place in every export; 1,151 tests; UX review fixed; ⚠️ Ron: CourseBuilder+ hand-test 20. All five phases of the course family plan are built. **Phases 2 and 3 ✅ Ron 2026-11-22** ("Accessibility+ checks out fine. Alignment+ is good now"); **Accessibility+ 1.1.0 and Alignment+ 1.1.0 prepared 2026-11-22** (packages built, privacy pages live; both submitted for certification and **both live on the Microsoft Store 2026-11-22**); then CourseBuilder+ 2.1.0 (⚠️ Ron: its hand-tests 19–20). **CourseBuilder+ run-through 2026-11-22** (plan 27.8): the whole loop with each program's own code and in CourseBuilder+'s windows on a copy of COP4834; its generated pages now carry a `<main>` landmark (Accessibility+'s fix on them had to be made by hand); its release files moved to the shared layout (`packaging/`, `artifacts/`, `Directory.Build.props`, `docs/release/STORE_SUBMISSION.md`; plan 27.9). **CourseBuilder+ hand-tests 19 and 20 passed (Ron, 2026-11-22); 2.1.0 prepared 2026-11-22** (plan 28.1: the package from `packaging/`, privacy live; WACK passed); **submitted for certification 2026-11-22**. **Start with its `CLAUDE.md`.**

- **`LearningCore\`** — **the one learning engine for every learning program** (Ron, 2026-11-11: *"I have more
  projects"*). `Eaglin.Learning.Core` and `Eaglin.Learning.Reports.Pdf` 1.0.0 (net10.0), moved out of PLC+ (1.10.1, 2026-11-20: written pieces in reports; since 1.9.0, 2026-11-20, **`Eaglin.Learning.Wpf`**, the window parts every PlusBook shares: Tools, Check for a new
  version, Send feedback; and since 1.7.0, 2026-11-18,
  **`Eaglin.Learning.Python`**, the Python engine moved out of Python+ for DataStructures+): content
  packages (Markdown items, Learn / Example / Exercise / Reference, quizzes, module checks), learners with PIN-locked
  progress files, mastery, the dashboard, signed reports. Subject-neutral: a program plugs in through `IChallengeRunner`
  and sets `LearningApp.Name` at start-up. Packed to `C:\nuget-local` by `build\pack.ps1`. Users: **Statistics+**
  (now); **PLC+** moves to it with its next release (its copies are frozen until then); **AppliedDatabase+** (from its
  first build). Repo `github.com/reaglin/LearningCore`
  (private, created 2026-11-11). **The software textbook: PlusBooks** (Ron, 2026-11-15; the name chosen the same day): these programs are a new kind of textbook —
  the edition, the instructor's course pack (by file or URL) and the learner's My Notes as layers; instructor tools in the
  app; the core always free, content purchased or pay as you go. `LearningCore\docs\TEXTBOOK-VISION.md`, `PLUSBOOK-FEATURES.md` (the tabs and features against a printed textbook), plan phases 3–8. **Two more PlusBook window requirements** (Ron, 2026-11-25, from the reviewers' general comments, for every PlusBook's future releases): the path hides to the left as help hides to the right (W.8), and **My notes** and **Ask the AI (optional)** on two tabs, the AI's tab with room to grow beyond a text box (W.9); in `PLUSBOOK-FEATURES.md` items 6–7 and each book's plan. **The PlusBooks' road** (Ron, 2026-11-25; `TEXTBOOK-VISION.md` V4–V7, Learning Core plan phase 9): the PlusBooks are **free on the Store**; (1) at least **six months of feedback** from students and teachers to settle the core; (2) **branded PlusBooks** for organizations or individuals on a topic, about **$2,000** to develop, with written expectations of SoftwarePlus and of the client (the client provides subject matter experts who review and give feedback); later, only after feedback on format, features and integration (other programs, LMS), investigate **one name and PIN across a learner's PlusBooks** and several PlusBooks under one **umbrella**. *Collapse Menu* becomes *Fold the parts* in each book with its next update (W.11). **A Print tab** (Ron, 2026-11-30): another tab, **Print**, with a text-based printable version of the module; it applies only to PlusBooks as they are prepared and published, so each adds it with its next release (W.12; `PLUSBOOK-FEATURES.md` item 10). **The outcomes on each module's page** (Ron, 2026-11-30, after Circuits+'s `OUTCOMES.md`: "we will be building lots of PlusBooks. Getting the features correct early will save us a lot of work later down the line"): under *What you will be able to do*, a table of what each outcome meets in each course guide the book follows, from the book's `OUTCOMES.md` mapping, drawn by the Learning Core from 1.35.0; each book adds it with its next release (W.13, item 11; the rule "Every PlusBook: its outcomes mapped to the courses" below).
  **Start with its `CLAUDE.md`.**

The live cross-app tracker (API-36 deadline + extension, per-app versions, privacy URLs, the
production-release protocol, open to-dos) is imported here so it is always in context:

@.claude/PLAYSTORE.md

## Every AI program: the latest AI Manager with every release (decided 2026-10-11)

Ron: *"the new releases will need to update to the latest version and this will be something that
must occur with every version that we release of all the programs that use the AI Manager."*

- **Every release of a program that uses AI Manager first moves it to the latest AI Manager
  version** (the csproj's `Eaglin.AiManager` + its WPF or WinForms package), even when the release
  needs nothing new from it. Every program then shows the same AI Settings, key help and fixes.
  Read AI Manager's `docs/DEVELOPMENT-PLAN.md` for what changed, fix what it changes, tests green.
- **Then a hand-test exe in that repo's `manual-test\`** (gitignored; the command is in its
  `docs/MANUAL-TESTING.md`). Ron tests that exe before anything goes to the Store. All the AI
  programs use this same pattern.
- **The packages are built locally, not kept in git.** On a computer that has just pulled AI Manager,
  run `AiManager\build\pack.ps1` to put the latest version in `C:\nuget-local` before building a program.
- Each program's `CLAUDE.md` says this at the top, and its `docs/DEVELOPMENT-PLAN.md` carries the
  two standing items (R.1 move to the latest AI Manager, R.2 the manual-test build).

| Program (repo) | AI Manager pinned | Hand-test exe |
|---|---|---|
| CourseBuilder+ (`PreseMaker`) | **1.9.0** (2026-11-16, for 2.0.2) | `manual-test\PreseMaker.exe` |
| VideoStories+ (`VideoStoriesPlus`) | **1.7.0** (2026-10-31) | `manual-test\VideoStoriesPlus.exe` |
| Assessment+ (`CIATLE`) | **1.7.0** (2026-10-31) | `manual-test\CIATLE.FCE.exe` |
| TrafficLab+ (`TrafficLabPlus`) | **1.7.0** (2026-10-31, for 1.1) | `manual-test\TrafficLabPlus.exe` |
| Gamify+ (`GamifyPlus`) | **1.7.0** (2026-10-31, for 1.2.0) | `manual-test\GamifyPlus.exe` |
| Author+ (`AuthorPlus`) | **1.9.0** (latest, 2026-11-06: store-quality speech and pronunciations, for the audiobook) | `manual-test\AuthorPlus.exe` |
| Accessibility+ (`AccessibilityPlus`) | **1.9.0** (2026-11-22, for 1.1.0) | `manual-test\AccessibilityPlus.exe` |
| Retirement+ (`EasyPeasyRetirement`) | none yet — the rule applies once it has an AI feature | `manual-test\EasyPeasyRetirement.exe` |
| AppliedDatabase+ (`AppliedDatabasePlus`) | **1.9.0** (2026-11-16, from its first build: Ask the AI and Google voices, optional) | `manual-test\AppliedDatabasePlus.exe` |
| PLC+ (`PLCPlus`) | **1.9.0** (2026-11-15: Ask the AI on the My notes tab, optional; merged to `main` 2026-11-17) | `manual-test\PLCPlus.exe` |
| PythonProgramming+ (`PythonPlus`) | **1.9.0** planned (Ask the AI and Module 7's AI exercises, optional) | `manual-test\PythonPlus.exe` |
| Alignment+ (`AlignmentPlus`) | **1.9.0** (from its first build, 2026-11-20: Suggest with AI, optional; checked latest for 1.0.0, 2026-11-21) | `manual-test\AlignmentPlus.exe` |

Update the "pinned" column when a program moves.

## Every project: `docs/DEVELOPMENT-PLAN.md` (decided 2026-09-16)

Every program Ron and Claude work on keeps its plan in **`{repo}\docs\DEVELOPMENT-PLAN.md`** —
always that name, always that place, so Ron knows where to look in any repo.
**`LMS-2-Website\docs\DEVELOPMENT-PLAN.md` is the model to copy.** Repos without one are **not**
retrofitted now: when Ron returns to an app for updates or new development, that work starts by
creating its plan (fold in any existing `*PLAN*.md` content, or reference it). Each repo's
`CLAUDE.md` carries a short pointer back to this section.

**Why:** Ron tracks many projects at once and reads this file to see, at a glance, what is
done, what needs him, and what is left.

**Shape:**
- Phases (`## Phase N — name`, with a mark on the heading once the whole phase is settled), each a
  table of numbered tasks: `| # | Task | Done when |`.
- A short "How an item is marked" legend near the top.
- An **"Open questions for Ron"** section: numbered, dated when asked and when answered; an
  answer turns into (or updates) a task.
- A **References** section **at the end** listing every other document a task depends on
  (`docs/PLAN.md`, `docs/MANUAL-TESTING.md`, `RELEASE.md`, a source/methods doc, …) — relative
  path plus one line on what it is for. List only documents that exist.

**Marks — three states, nothing more elaborate:**

| Mark | Means |
|---|---|
| *(no icon)* or ⬜ | to do — not started or still being built (either is fine) |
| ⚠️ | **action needed** — built and tested, waiting for Ron to verify; *or* Ron returned it with a comment; *or* blocked on an answer from Ron. Say what the action is in the row |
| ✅ | done — built, tested, **and verified by Ron** |

Dropped items may be struck through with ❌ and the reason (as LMS-2-Website does).

**The flow each item moves through:** specification → questions → coding → testing →
UI/UX review → human testing (Ron or others) → ✅ verified, or returned with a comment/action
(stays ⚠️ with the comment recorded, then back to coding). Claude never marks an item ✅ on its
own — passing tests and a clean UX review earn ⚠️; only Ron's confirmation earns ✅. Update the
plan in the same commit as the work.

## Every Store submission: `RELEASES.md` (decided 2026-11-20)

Ron: *"now that I have a lot of products going to the store"* — **`RELEASES.md`** (in this folder) is the one table of
every product's versions: **Version, Submitted, Approved, Status** (Status: has the product changed since that
submission — Superseded, In certification, Live — no changes, Live — changed since, Prepared, not submitted).
**Every session that submits a version, hears that one is live, or prepares a new package updates its row**
(and marks the version before it Superseded), in the same commit as the release work. A new product gets its rows
from its first package. When a session finishes work on a product with a live version, it refreshes that row's
Status (commits since the submission). Microsoft Store and Google Play alike.
**A session that adds or changes a row there also updates `SoftwarePlus\site\apps.json`** (a new program on the Store, a
rename, a new icon, a new one-line summary) and deploys it (`.\deploy.ps1 -Only apps.json`): it is the list of every Store
program that floridacourserepo.com's home-page panel shows at random (CIATLE-REPO plan Phase 10, 2026-11-21). Icons and
pages must be on `https://softwareplus.ai`, Store links on `https://apps.microsoft.com`, or the panel leaves the program out.

## Every announcement email: the MailChimp template (decided 2026-11-30)

Ron: *"this was a very good format/template for the email."* **`BMPFast_2\docs\release\announcement-mailchimp.html`** is the
model for every program's release or announcement email. Ron pastes it into a MailChimp **Code (HTML) block**. Shape: one
600 px column of inline-styled `div`s, **each section its own coloured block** — a colourful *Introducing* banner (gradient with a
solid fallback, the Store button); *It works with…* and *What's new* as light tints with a coloured left bar; **the links (features
page, examples) as the brightest block with big buttons — the main call to action**; *Getting started* as numbered steps (circles
beside white boxes, a table for alignment); then about us, licenses and contact in grey. Keep the words as written (the text lives
in the release's `ANNOUNCEMENT-*.md`); swap the colours to the program's own.

## Every program: the "+" names (decided 2026-09-26)

Ron likes the **Gamify+ / Author+** naming and is moving the Store programs to it. A rename is an
ordinary Store **update**, not a new app: the Store listing, its link and Store ID, the installs,
ratings and reviews all stay; the **package identity never changes** (Gamify+ is
`DeanEaglin.Gamify` and shows "Gamify+"). **Each rename is done with that program's next version,
as Ron works on it** — not all at once.

**Names reserved in Partner Center by Ron (2026-09-26):**

| Program (repo) | Store name now | New name — reserved | Status |
|---|---|---|---|
| PreseMaker (`PreseMaker\`) | PreseMaker | **CourseBuilder+** | **2.0.0.0 live 2026-09-29** (tagged `v2.0.0`; name moved onto the existing PreseMaker product); **2.0.1.0 live 2026-10-05** (tagged `v2.0.1`); **2.0.2.0 live ~2026-10-15** (submission 14; the 2026-10-14 package, not recorded as live at the time; tagged `v2.0.2` 2026-11-16); **2.0.3.0 live 2026-11-18** (tagged `v2.0.3`; Discussions, Course Project, …); **2.0.4.0 live 2026-11-21** (tagged `v2.0.4`; a course from an LMS export, import item by item); privacy now `https://softwareplus.ai/coursebuilder/privacy/` (the old PunchMonkeyServer addresses redirect there) |
| CIATLE (`CIATLE\`, the CIATLE.FCE app) | CIATLE-FCE | **Assessment+** (changed from ProgramAssessment+ by Ron, 2026-09-29; reserved — on the existing CIATLE-FCE product via Manage app names, not a new product) | **2.0.0.0 live as Assessment+ 2026-10-01** (tagged `v2.0.0`; .NET 10, AI Manager; privacy `https://softwareplus.ai/assessment/privacy/index.html`) |

Others Ron has floated (not reserved yet): SMADA → **Hydrology+**.
**VideoStories+** (`VideoStoriesPlus`, Ron, 2026-10-10; **reserved in Partner Center**): new, so it ships
as VideoStories+ at 1.0; its icon carries the "+" (plan 7.1).
**EasyPeasyRetirement → Retirement+** (Ron, 2026-10-10; **reserved in Partner Center** the same day):
not yet on the Store, so it ships as Retirement+ at 1.0. Done 2026-10-10: the icon (the shaded nest
egg with a blue "+" on #1F4E8C, `EasyPeasyRetirement\packaging\make-icon.py`), SoftwarePlus.ai, and
the in-app name (manifest DisplayName, window title, About with its softwareplus.ai link, dialogs);
⚠️ Ron to look.

**What a rename changes** (in the program's next version):
- The package manifest's **DisplayName** (and the VisualElements display name) — it must match the
  reserved name exactly, or Partner Center refuses the upload.
- What a person reads: window titles, Help ▸ About, help text, dialogs, generated documents that
  name the program, the Store listing text, and any logo or screenshot that shows the name.
- The privacy page: a new page under the new name on PunchMonkeyServer, **with the old address
  kept working** (Gamify+'s page answers on three routes).
- Partner Center, when it is submitted: the listing's **Product name** set to the new name; after
  it is live, the old name may be deleted (an app always keeps at least one).

**Deleting a product that was never published** (to free its name, as Python+ was for the PSF, 2026-11-23): withdraw any submission in certification, then use the **"…" menu right next to the product's title** in Partner Center (Ron, 2026-11-23).

**What a rename does not change:** code names, namespaces, assembly and repo names, the package
identity, and the folders people's files are saved in (Gamify+ still saves to
`Documents\GamifyPlus`) — renaming those would lose people's work or break installs. "The program
is called X+ in front of a person, and keeps its code name in the code" — Gamify+'s rule.

**The "+" is in the icon too — it is the suite's theme** (Ron, 2026-09-29: *"The + is in the icon
for Gamify+, CourseBuilder+, and now in Assessment+ so it is the theme"*). Every "+" program's icon
is one simple white mark on the program's own colour, with a **"+"** as part of the mark: Gamify+,
CourseBuilder+ (the open book and plus), Assessment+ (the Plan → Implement → Assess → Revise loop
round a plus, `CIATLE\msix\make-store-assets.py`). **Author+ is next** — Ron: *"for Author+ we will
want to stick to the theme with the + in the icon"* (a task in `AuthorPlus\docs\DEVELOPMENT-PLAN.md`).
Hydrology+ follows if SMADA is renamed.

## Every program: "Created by Dr. Ron Eaglin" in About (decided 2026-09-25)

Ron: "it is time to start the marketing." Every program's **Help ▸ About** (or its About page)
shows **"Created by Dr. Ron Eaglin"** with his picture. **Not retrofitted now**: add it the next
time each program is updated, as a task in its `docs/DEVELOPMENT-PLAN.md`, and tick it off here.

- **The picture:** `C:\Users\ronal\OneDrive - Daytona State College\Pictures\Ron Eaglin (self)\Dr_Ron_Icon.jpg`
  (1024 × 1024; a copy is in `GamifyPlus\resources\images\dr-ron-eaglin-1024.jpg`). Ship a 256 px
  copy with the app (`magick … -resize 256x256 -quality 88`), shown at about 96 px with rounded corners.
- **The words:** "Created by Dr. Ron Eaglin" as a heading beside the picture, and a line under it
  suited to the program. **GamifyPlus** is the model (MainWindow.xaml, About: an `ImageBrush` on a
  rounded `Border`, the jpg as a WPF `Resource`).
- **MAUI apps:** the same card on the About/Settings page. Store listings keep the developer name
  each store has (Dean Eaglin on Play).
- **Games** made with a program credit the designer where Ron designed the game: GamifyPlus writes
  "Original game design by Dr. Ron Eaglin" on Pyramath, Fractazmic and I See Cards, and "Made with
  Gamify+" on every game.

| Program | Created-by in About |
|---|---|
| GamifyPlus | ✅ done 2026-09-25 |
| AuthorPlus, CIATLE (CIATLE-FCE), EasyPeasyRetirement, LMS-2-Website, PreseMaker, SeaGit (SEAGit), SMADA10, Statistle | built 2026-09-26 (Ron asked for all the Store programs at once) — committed and pushed; ⚠️ each waits for Ron to look, and ships with that program's next Store update |
| AiManager (its exe) | on next update |
| TrafficLabPlus | ✅ shipped in 1.0 (live 2026-10-10); Ron looked 2026-10-10 |
| AccessibilityPlus | built 2026-10-29; ships in 1.0.1 (the 1.0.0 package has no About); ⚠️ waits for Ron to look |
| VideoStoriesPlus | ✅ shipped in 1.0 (live 2026-10-14) |
| EasyPeasyGPX, Any6_FitnessTracker, NaViViewer, PunchMonkey, AppOpenerAndTimer | on next update |

## Every program: Help ▸ About links to its SoftwarePlus.ai page (decided 2026-09-30)

Each Store program's **Help ▸ About** (or About page) gets a link to **its own page on
https://softwareplus.ai**. The link goes beside the "Created by Dr. Ron Eaglin" card, with the
words "More about {program}, with help and examples: softwareplus.ai/{folder}". **Not
retrofitted now**: add it the next time each program is worked on, as a task in its
`docs/DEVELOPMENT-PLAN.md`. It **ships with that program's next Store release**, and the site is
updated in the same release (above). Tick it off here.

| Program | Its page | About link |
|---|---|---|
| Gamify+ (`GamifyPlus`) | https://softwareplus.ai/gamify/ | on next update |
| CourseBuilder+ (`PreseMaker`) | https://softwareplus.ai/coursebuilder/ | ✅ in 2.0.1 (live 2026-10-05): About links to the CourseBuilder+ page and its privacy policy |
| Assessment+ (`CIATLE`) | https://softwareplus.ai/assessment/ | ✅ in 2.0.0.0 (live 2026-10-01): About links to softwareplus.ai, the Assessment+ page and its privacy policy |
| Author+ (`AuthorPlus`) | https://softwareplus.ai/author/ | on next update (before 1.0 ships, if possible) |
| Statistle | https://softwareplus.ai/statistle/ | on next update |
| SMADA (`SMADA10`) | https://softwareplus.ai/smada/ | shipped in 1.1.0 (live 2026-10-15): About links to the SMADA page and its privacy policy; ⚠️ waits for Ron to look |
| SEAGit (`SeaGit`) | https://softwareplus.ai/seagit/ | on next update |
| LMS-2-Website | https://softwareplus.ai/lms-2-website/ | before 1.0 ships |
| Retirement+ (`EasyPeasyRetirement`) | https://softwareplus.ai/retirement/ | built 2026-10-10 (About links to softwareplus.ai/retirement); ships in 1.0; ⚠️ waits for Ron to look |
| TrafficLab+ (`TrafficLabPlus`) | https://softwareplus.ai/trafficlab/ | shipped in 1.0 (live 2026-10-10): About links to the TrafficLab+ page; ✅ Ron looked 2026-10-10 |
| VideoStories+ (`VideoStoriesPlus`) | https://softwareplus.ai/videostories/ | shipped in 1.0 (live 2026-10-14): About links to the VideoStories+ page |
| Accessibility+ (`AccessibilityPlus`) | https://softwareplus.ai/accessibility/ | built 2026-10-29 (About links to the page and its privacy policy); ships in 1.0.1 |

## Every program: Help ▸ About links to its Store page, its page and all programs (decided 2026-10-30)

Ron: *"The Help->About on all the apps should have a link to the location of the app on the Windows App Store. They
should also have a link to their subdirectory on SoftwarePlus.ai and a link to all programs."* So each program's
**Help ▸ About** has three links, beside the "Created by Dr. Ron Eaglin" card (and the privacy link where it has one):

- "More about {program}, with help and examples: softwareplus.ai/{folder}" (the rule above)
- "{program} on the Microsoft Store (updates, ratings and reviews): apps.microsoft.com/detail/{Store ID}"
- "All of Dr. Ron Eaglin's programs: softwareplus.ai" → `https://softwareplus.ai/#programs`

**Accessibility+ is the model** (`AccessibilityPlus\src\AccessibilityPlus.App\AboutWindow.xaml`). **Ron asked for every
program at once (2026-10-30: "Update all the other apps' About now")** — all built, tested and pushed the same day, each with
a ⚠️ plan item; each ships with that program's next Store release. A program not yet on the Store adds the Store link once
Partner Center gives its Store ID. A **new** program has all three from its first version.

| Program | Store page | About links (built 2026-10-30, commit; ⚠️ Ron to look, ships with the next release) |
|---|---|---|
| Accessibility+ (`AccessibilityPlus`) | https://apps.microsoft.com/detail/9P89JG9TR6TB | `173e8b4`, shipped in 1.0.1 (live 2026-10-31) |
| Gamify+ (`GamifyPlus`) | https://apps.microsoft.com/detail/9NT6TCCNDC1V | `cbcddb9` (plan 9.25) |
| CourseBuilder+ (`PreseMaker`) | https://apps.microsoft.com/detail/9MT854NV3FGF | `5b0dc0f` (plan 20.16) |
| Assessment+ (`CIATLE`) | https://apps.microsoft.com/detail/9PFNSN40RBZ4 | `73de8bd` (plan 45.7) |
| Statistle | https://apps.microsoft.com/detail/9MV608S7M9X6 | `dfa8a63` (plan 5.6) |
| SEAGit (`SeaGit\SEAGit`) | https://apps.microsoft.com/detail/9P7Z72K774JN | `ef748b1` (no plan file in that repo) |
| SMADA (`SMADA10`) | https://apps.microsoft.com/detail/9NNTZ8389WTK | `c0f5681` (plan 7.9); the About's Close button (worked only with Esc) fixed in `0066dad` (plan 7.10) |
| TrafficLab+ (`TrafficLabPlus`) | https://apps.microsoft.com/detail/9P5NGQF4HRPD | `01a1065` (plan 9.2) |
| VideoStories+ (`VideoStoriesPlus`) | https://apps.microsoft.com/detail/9NZWP2LCCPK7 | `48180b1` (plan 7.8) |
| BMPFast Plus (`BMPFast_2`) | https://apps.microsoft.com/detail/9N19ZF13ML3X | `a3b45b6` (plan 10.44); its missing privacy link added too |
| Author+ (`AuthorPlus`) | https://apps.microsoft.com/detail/9MZCBQVSSDVG | `b07b674` page + all programs (plan 4.10); Store link added 2026-11-05 (4.11), ships in 1.0.0 |
| LMS-2-Website | not on the Store yet | `12685de` page + all programs (plan 6.13); Store link when there is an ID (5.6) |
| Retirement+ (`EasyPeasyRetirement`) | not on the Store yet | `92350c9` all programs added (plan 4.6); Store link when there is an ID (5.6). Its build failed the NuGet audit (NU1902/NU1903, `System.Security.Cryptography.Pkcs` 8.0.1 via PDFsharp): fixed in `2aac223` with a direct Pkcs 10.0.13 reference (plan 4.7) |

## Every program: Help ▸ Check for a new version (decided 2026-10-30)

Ron: *"Is it possible on the Help menu to add a 'check for new version?'"* … *"Add this to all the Windows Store Apps."*
Each Store program's **Help** menu has **Check for a new version…**: it asks the Microsoft Store (`Windows.Services.Store`,
so the App project targets `net10.0-windows10.0.19041.0`) whether a newer version is out — "You have the latest version
(x.y.z)", or it offers to download and install it (the Store shows its progress). A copy not installed from the Store (a
hand-test exe) says it cannot check and offers the Store page. **Accessibility+ is the model**
(`AccessibilityPlus\src\AccessibilityPlus.App\StoreUpdates.cs`). Built for every Store program at once; each ships with that
program's next Store release, and its Store path can only be tried in the Store-installed copy after that (⚠️ in each plan).
A **new** Store program has it from its first version (Author+, LMS-2-Website and Retirement+ when they reach the Store).

| Program | Built (commit, plan item) |
|---|---|
| Accessibility+ (`AccessibilityPlus`) | `60134f0` (plan 7.9), shipped in 1.0.2 (live 2026-11-05); ⚠️ Ron to try it in the Store copy |
| Gamify+ (`GamifyPlus`) | `4da1205` (plan 9.26); a button in its About section (it has no Help menu) |
| CourseBuilder+ (`PreseMaker`) | `922c259` (plan 20.17); a button in its About window (no menu bar); in the 2.0.2 notes |
| Assessment+ (`CIATLE`) | `8eacb68` (plan 45.8); in both Help menus (main window and course editor). One test fails on the new EGN3214 FA26 export in Downloads (27 items, the test expects more than 40) — not this change |
| Statistle | `29fb5ee` (plan 5.7; 5.8 Pkcs audit fix). Its privacy wording settled by F.3: the live policy's *Network use* names Check for a new version (closed 2026-12-01) |
| SEAGit (`SeaGit\SEAGit`) | `1d33aee` (no plan file, no tests). ⚠️ The next Store build must be 1.0.6 (the 1.0.5.0 .msixupload in `AppPackages` was rebuilt with this change); the untracked Inno Setup script still points at `bin\Release\net8.0-windows`; its privacy page and About say it makes no connection |
| SMADA (`SMADA10`) | `3ea38d7` (plan 7.11); its Store listing says "no network use" — soften at the next release (the check goes online only when asked) |
| TrafficLab+ (`TrafficLabPlus`) | `2e251e9` (plan 9.3) |
| VideoStories+ (`VideoStoriesPlus`) | `8107226` (plan 7.9) |
| BMPFast Plus (`BMPFast_2`) | `9800e38` (plan 10.45); a copy from a setup file is pointed to the Store. `tools/review_outstanding.py` not run yet (it writes SoftwarePlus and the BMPTrains spreadsheet, then needs a deploy) |
| Author+ (`AuthorPlus`) | 2026-11-05 (plan 4.13), ships in 1.0.0 |

## Every program: Help ▸ Send feedback (decided 2026-11-20) — priority for each next version

Ron: *"creating a seamless path for feedback for all the programs … I would want to review the comments and mark for
implementation or discard. I am really looking for the option that is easiest for me."* Chosen 2026-11-20:

- **In each program:** **Help ▸ Send feedback…** beside Check for a new version, the same words everywhere. It opens
  `https://softwareplus.ai/feedback/?program=<folder>&version=<x.y.z>` in the browser — no form inside the program, no
  network code. Tooltip: "Tell us about a bug, a suggestion or anything you noticed — it goes to Dr. Ron Eaglin."
- **On the site** (SoftwarePlus plan phase 9): one form (one text box — "bugs, suggestions or feedback, just let us know";
  no kind to choose; an **optional** email, so a person may stay anonymous), and **one private inbox for every program**
  where Ron marks each item **Implement** or **Discard**; where an email was left, **Copy reply** gives a reply to paste.
  **No email to Ron** (Ron: *"I get too much email as it is"*). Not Isso: approving there publishes.
  **Live 2026-11-20** (SoftwarePlus phase 9, set up and tested by Ron): the form https://softwareplus.ai/feedback/, the inbox
  https://softwareplus.ai/feedback/inbox/ (`SoftwarePlus\docs\FEEDBACK-SETUP.md`). Sessions read the Implement list with the
  password in `%LOCALAPPDATA%\SoftwarePlus\feedback-credentials.txt` (its part 6); without that file, say so and go on.
- **Implement → the plan.** At the start of every round of work on a program, a session reads that program's items marked
  Implement (SoftwarePlus 9.4) and adds each as a task in its `docs/DEVELOPMENT-PLAN.md`, quoting the item, date and
  version; the inbox then shows them In plan. Never acts on Discard or New items.
- **Privacy — part of the same release, not later** (Ron, 2026-11-20: *"when we update the software with the feedback, the
  privacy policy changes will also need to be completed"*): the release that adds Help ▸ Send feedback also adds the section
  "Feedback you send" (`SoftwarePlus\docs\FEEDBACK-SETUP.md`, "The privacy paragraph") to that program's privacy page on
  SoftwarePlus.ai, updates its effective date, deploys it (`-Only <folder>`), and brings any privacy text in the program or
  its Store listing in line. **A release with the menu item is not finished until its privacy page is live** — plan item F.3.
- **PlusBooks: feedback about a page** (Ron, 2026-11-25, for every PlusBook): the My notes tab's **Send feedback about this page** and Report-style buttons add `&module=<module>.<item>` (`…/feedback/?program=chemistry&version=1.0.0&module=6.7`) so Ron sees which page a comment is about; the site's form takes it with its next update (SoftwarePlus plan 9). Each PlusBook's plan W.10; GeneralChemistry+ is the model.
- Every program's plan carries **F.1** (the menu item), **F.2** (Implement → plan) and **F.3** (its privacy page) under "Priority for the next
  version"; it ships with that program's next Store release. A **new** program has it from its first version. The Android
  apps (no plans yet) add it on their next update, on the About/Settings page.

| Program | Site folder | Planned |
|---|---|---|
| CourseBuilder+ (`PreseMaker`) | `coursebuilder` | ⚠️ **built 2026-11-20** (Tools-row button + About link; privacy page live); ships in 2.1.0 (submitted 2026-11-22) |
| Assessment+ (`CIATLE`) | `assessment` | plan F.1–F.3 (2026-11-20) |
| Gamify+ (`GamifyPlus`) | `gamify` | plan F.1–F.3 (2026-11-20) |
| Author+ (`AuthorPlus`) | `author` | plan F.1–F.3 (2026-11-20) |
| Statistics+ (`Statistle`) | `statistle` | plan F.1–F.3 (2026-11-20) |
| SMADA (`SMADA10`) | `smada` | plan F.1–F.3 (2026-11-20) |
| TrafficLab+ (`TrafficLabPlus`) | `trafficlab` | plan F.1–F.3 (2026-11-20) |
| VideoStories+ (`VideoStoriesPlus`) | `videostories` | plan F.1–F.3 (2026-11-20) |
| Accessibility+ (`AccessibilityPlus`) | `accessibility` | ⚠️ **built 2026-11-22** (Help menu; privacy page live 2026-11-22); ships in 1.1.0 |
| BMPFast Plus (`BMPFast_2`) | `bmpfast` | plan F.1–F.3 (2026-11-20) |
| AppliedDatabase+ (`AppliedDatabasePlus`) | `applieddatabase` | plan F.1–F.3 (2026-11-20) |
| DataStructures+ (`DataStructuresPlus`) | `datastructures` | plan F.1–F.3 (2026-11-20) |
| Tinnitus+ (`TinnitusPlus`) | `tinnitus` | plan F.1–F.3 (2026-11-20) |
| PLC+ (`PLCPlus`) | `plcplus` | plan F.1–F.3 (2026-11-20) |
| PythonProgramming+ (`PythonPlus`) | `python` | plan F.1–F.3 (2026-11-20) |
| WebDevelopment+ (`WebDevelopmentPlus`) | `webdevelopment` | plan F.1–F.4 from its first version (2026-11-20) |
| LMS-2-Website | `lms-2-website` | plan F.1–F.3 (2026-11-20) |
| Retirement+ (`EasyPeasyRetirement`) | `retirement` | plan F.1–F.3 (2026-11-20) |
| SEAGit (`SeaGit\SEAGit`) | `seagit` | plan F.1–F.3 (2026-11-20) |
| EasyPeasyGPX, NaViViewer, PunchMonkey, Any6, AppOpenerAndTimer | `projects/<app>` | on next update (no plan file yet) |

## Every PlusBook: its outcomes mapped to the courses, on each module's page (decided 2026-11-30)

Ron, after reading Circuits+'s `docs/OUTCOMES.md`: *"it is so good I should add it as a section in the module header text showing the
mapping of outcomes for that module"* … *"The Outcome map goes to the core, it goes into the rules."* … *"we will be building lots of
PlusBooks. Getting the features correct early will save us a lot of work later down the line."*

- **`docs/OUTCOMES.md` in every PlusBook**, generated by the book's outcomes script from the content: each module's outcomes, the
  items that teach each one and the questions that test it, the gaps found, and **the mapping** — every outcome, objective and lab of
  each course guide the book follows, with the book's outcomes (or Lab items) that meet it. The mapping is written by hand, once, in
  the script, which stops on any id the content does not have; what a book leaves to the course is said on the page, in Ron's words.
- **A PlusBook accompanies a real course** (Ron, 2026-11-30): *"the books are meant to accompany an actual course that has a professor and is guiding the course. There will be situations where we do not meet all the outcomes, and there will also be situations where we have gaps in the learning. That is not a big issue because we do expect that the professor is in charge of the course will be able to identify these and steer the course in the direction that they need to go. This is an accompaniment to a real course."* So a gap is listed in `OUTCOMES.md` for the
  instructor to see and steer by, not treated as a fault the book must close; content is written to fill one only when Ron asks.
- **The same script writes `outcome-map.json`** into the content package; the **Learning Core** (1.35.0) reads it
  (`ContentPackage.OutcomeMap`), draws the module page's section **The courses these outcomes meet** (`OutcomeMap.Markdown`, a table
  under *What you will be able to do*, one column per course guide) and checks it in the content check. The format and the steps:
  `LearningCore\docs\OUTCOME-MAP.md`.
- **Every book in development has it before its first release; every published book adds it with its next version** (Ron,
  2026-11-30: *"extend W.13 to everything in development and mark it as something to complete in new versions of already published
  books"*; Learning Core plan W.13; item 11 of `PLUSBOOK-FEATURES.md`). A new PlusBook has it from its first version. **Circuits+ is
  the model** (`tools/make_outcomes.py`).
- **With W.12, a Print tab** (a text-based printable version of the module), these are the two PlusBook features added 2026-11-30.
  Both are rows W.12 and W.13 in every PlusBook's plan.
- **W.14, every screen fits 1280 × 720** (Ron, 2026-11-30: *"All the screens should fit the 1280x720"*): the window, every dialog,
  pop-out and Tool fully usable in a 1280 × 720 screen (a 1920 × 1080 laptop at 150 %, or 1366 × 768 at 100 %; work area about
  1280 × 680), and no window ever placed or restored off-screen. The books' MinWidth 1100 / MinHeight 640 ran off a TV at 300 %.
  **Instrumentation+ is the model** (`ScreenFit`, tested at 1280 × 680); it moves into `Eaglin.Learning.Wpf` (Learning Core plan
  W.14, `PLUSBOOK-FEATURES.md` item 12). Books in development meet it before their first release; published books with their
  next version. A row W.14 in every PlusBook's plan.
- **W.13b, where each outcome is met** (Ron, 2026-12-03: "in the Book Outcomes, we should note if the outcome is met with another book, a later module, planned for {book/part}, included … You could use that code mf=ManufacturingFundamentals+, plc = PLC+, c=Circuits+ to denote if met in another book."): `OUTCOMES.md` marks each guide outcome as met here, in module `M24`, in
  another book (`plc:M5`), `planned: mf/Part V`, or left to the course; the book codes are in `LearningCore\docs\OUTCOME-MAP.md`.
- **W.16, a Feedback tab** (Ron, 2026-12-03: *"We are going to give feedback its own tab … We want to encourage feedback. We will only give
  feedback back to the program that has been addressed and it can simply be opening a page from the website that is a summary of feedback
  and resolution. (We want to keep it simple)"*): the tab holds Send feedback about this page and opens softwareplus.ai's page of what was
  changed from feedback and in which version (SoftwarePlus plan 9.9). Most books now enter **continuous improvement** from feedback.
- **W.17, the start-up fix into the Learning Core** (Robotics+'s `docs/STARTUP-PERFORMANCE.md`), done when the next program is prepared
  for release (Ron, 2026-12-03).
- **W.15, a splash screen while the book loads** (Ron, 2026-12-03: *"a lightweight screen that pops up when the user runs the program … The
  screen would disappear when the main screen is complete"*; *"we will add to all new versions of existing and all future PlusBooks. We will
  also need a good PlusBook logo"*): WPF's own `SplashScreen`, shown at once, closed when the first window has rendered (or before a start-up
  error); the book's color and mark, "Loading the book…" and **the PlusBook logo**: **candidate B** (Ron, 2026-12-03), an open book on a tile with the amber "+" at its
  upper right, in `LearningCore\branding\plusbook-logo\candidate-B\`. **Robotics+ is the model**; the helper
  moves into `Eaglin.Learning.Wpf` (Learning Core plan W.15, `PLUSBOOK-FEATURES.md` item 13). Every published PlusBook adds it with its next
  version, every new one has it from its first. A row W.15 in every PlusBook's plan. **Feedback within 3 seconds** (Ron, 2026-12-03: "A user will typically wait 3 seconds when launching a program for some form of feedback. Any more than that then they will likely try to load it again. The form of feedback is not as important as simply having something to indicate to them that the program is loading."): the splash, or any first screen, appears well within 3 s of launch, cold launches included; then the load is shortened or hidden behind the learner screen (Ron: "bring up the opening screen faster so that the user is occupied with logging in or creating themselves as a user").

| PlusBook | W.13 (2026-11-30) |
|---|---|
| Circuits+ | built (Learning Core 1.35.0), the model; ⚠️ Ron's book round |
| CollegeCalculus+ | built 2026-11-30 (now on Learning Core 1.39.1; MAC2311, MAC2312, MAC2313, MAP2302; 243 outcomes, 5 optional gaps kept for the instructor; MAC2281–2283 requested 2026-12-01, columns when published); ⚠️ Ron: the mapping and a module page |
| Accounting+ | built 2026-11-30 (now on Learning Core 1.39.1; ACG2021, ACG2071; 164 outcomes, 8 gaps kept for the instructor, Ron 2026-12-01); ships with 1.1.0, with W.12 and W.14 (readiness round 2026-12-01); ⚠️ Ron: round 13 |
| Physics+ | built by its session (d152b57, on 1.36.1; each page shows its own Part's courses; 20 guide outcomes left to the course, listed for the instructor); on the core's `OutcomeMarkdown` with `"parts"` from 1.40.1 (readiness round, 2026-12-01; ships with the next version) |
| Instrumentation+ | in development: in its plan; its session adds the mapping with each module's content |
| AppliedDatabase+ | built 2026-12-01 (readiness round, Learning Core 1.40.1; COP4708 and COP4709, the book's own outcomes, and the statewide COP2700 and COP4710; 158 outcomes, 8 guide outcomes left to the course); ⚠️ Ron: the mapping, hand-test round 12 |
| HumanAnatomy+ | built 2026-12-01 (readiness round, Learning Core 1.39.1; BSC1085C, BSC1085L, BSC1086C, BSC1086L; 203 outcomes, 14 guide outcomes left to the course); ships in 1.1.0; ⚠️ Ron: round 11 |
| MusicTheory+ | built 2026-12-01 (readiness round, Learning Core 1.39.1, with W.12 and W.14; MUT1111, MUT1112, MUT1241, MUT1242; 94 outcomes, mapped to the topics the colleges' descriptions share until the guides exist, 2 gaps: sight singing); ships in the rebuilt 1.1.0; ⚠️ Ron: round 12 |
| GeneralChemistry+ | built 2026-12-01 in its readiness round (Learning Core 1.39.1; CHM2045/C/L, CHM2046/C/L; 129 outcomes, 23 guide outcomes left to the course); W.12 and W.14 too; ⚠️ Ron: round 10 |
| PLC+ | built 2026-12-01 in its readiness round (Learning Core 1.40.0; ETS1542C, ETS2542C, ETS1542, ETS2544C, the four Florida PLC courses offered most; 42 outcomes, 5 guide outcomes left to the course; ETS1540's guide requested); W.8–W.12 and W.14 too; ships in 1.2.0; ⚠️ Ron: hand-test 19 |
| Statistics+ | built 2026-12-01 in its readiness round (now Learning Core 1.40.1; EGN3443, STA2023 and **STA3032** (mapped 2026-12-01 when its guide was published), the guides for Ron's course, the most offered and the engineering equivalent; 119 outcomes with Module 15 written, 2 optional EGN3443 outcomes left to the course); W.8, W.10–W.12 and W.14 too; **2.2.0 prepared 2026-12-01**; ⚠️ Ron: rounds 2026-12-01 and 12-01b, WACK and upload |
| PythonProgramming+, DataStructures+, WebDevelopment+ | published: W.12 and W.13 rows in each plan, with the next version |
| CollegeAlgebra+ | built 2026-12-01 (readiness round, Learning Core 1.40.1; MAC1105 and MAT1033 per Miami Dade's competencies until the repository's guides, requested, exist); ⚠️ Ron: round 9 |

## Every Store program: the usability checklist (decided 2026-10-31)

Ron: *"The most important items for this round is to ensure that every application has a high level of usability …
localized help, tooltips, descriptive labels"* and *"we are looking for some consistency in the applications."*
**`USABILITY-CHECKLIST.md`** (in this folder) is the one list every program meets the same way: each screen says what it
is for with local help, every control has a label and a tooltip (disabled ones say why), inputs say what to type, feedback
and errors in plain words, no surprise loss of work, the same Help menu, About and Check-for-a-new-version wording. Its end
holds the **manual-test template**: each program's `docs/MANUAL-TESTING.md` has a "Round 2026-11 — usability" part in that
shape, and a current hand-test exe in `manual-test\`. UX reviews check against the list. The 2026-10-31 round's reviews are
in each repo's `docs/ux-reviews/2026-10-31-pre-release.md`; the fixes are ⚠️ plan rows tagged "UX review 2026-10-31".
`https://softwareplus.ai/status.html` (not linked) shows every program's version, release status, changes and site state.

## Every project: the development cycle (decided 2026-09-17)

Applies to all development, in every repo, in this order:

1. **Operational first.** The code runs and does the task that was asked — including building
   or extending its test suite as part of the work, not after. Nothing moves on until this holds.
2. **UI/UX second.** Every interface that is added or changed must pass a **cognitive
   walkthrough** and a **heuristic evaluation** (Nielsen's heuristics) before it goes to Ron.
   Use the `ux-reviewer` agent on the screens/pages touched; fix what it finds, or record why
   not. Record the review in the plan item (e.g. "UX: walkthrough + heuristics passed, 2 fixes").
   - **Err on the side of better instructions. Never assume the user knows how to use the
     software** — say what a screen is for, what to do next, what a setting means, and what
     went wrong in words a first-time user can act on.
   - A review read from source cannot judge rendered visuals (contrast, spacing, layout at
     scale); look at the running app for those (see memory on WPF window capture).
3. **Human testing.** Ron or other testers use it (hand-tests in `docs/MANUAL-TESTING.md`
   where the repo has one). The item sits at ⚠️ until then.
4. **Full circle.** What human testing returns — comments, confusion, bugs — becomes new plan
   items or ⚠️ comments and feeds the next round of code generation, back through steps 1–3.

## Conventions shared by all the MAUI apps

- **Toolchain:** Visual Studio 2022 17.14 + `dotnet` CLI. Repos are targeted to
  **.NET 10 / `net10.0-android` (API 36)**; the .NET 10 SDK (10.0.400), `maui-android`
  workload, and Android SDK platform 36 were installed 2026-08-22. net10.0-android builds
  need **JDK 17**: pass `-p:JavaSdkDirectory="C:\Program Files (x86)\Android\openjdk\jdk-17.0.14"`
  (the PATH default is jdk-11, which is too old). Always build with `-f <tfm>-android`;
  iOS/MacCatalyst targets are not built on Windows.
- **Upload keys:** all in `C:\keystores\` (Play App Signing is on, so these are *upload* keys).
  `C:\keystores\aliases.txt` maps keystore → alias. Passwords are **never** committed: the
  sibling apps read them from a gitignored `Directory.Build.props` at the repo root
  (`Directory.Build.props.template` shows the shape); Any6 currently uses env vars via
  `publish-release.ps1` — align it to `Directory.Build.props` when convenient.
  Before signing, verify the cert with `keytool -printcert -jarfile <aab>` against the
  fingerprint recorded in that app's `RELEASE.md` — two apps (Any6, PunchMonkey) have
  look-alike keystores that are *not* the registered upload key.
- **Release shape per repo:** `RELEASE.md` (checklist, key fingerprints, Play steps),
  `store/` or `store-assets/` (listing art + `release-notes-<ver>.txt`), and a signed-AAB
  publish step (`dotnet publish … -c Release -p:AndroidPackageFormat=aab`, output in
  `bin\Release\<tfm>-android\publish\*-Signed.aab`). Every Play upload needs a higher
  `ApplicationVersion` (versionCode).
- **Device smoke test before upload:** install the Release *APK* from the same publish folder
  (`adb install -r`), uninstalling any Play-installed copy first (Google re-signs, so
  signatures mismatch), exercise the core flow, check `adb logcat` for FATAL/exceptions.
  Test phone: Samsung Galaxy S24 Ultra (SM-S928U, Android 16); adb is at
  `%LOCALAPPDATA%\Android\Sdk\platform-tools\adb.exe`. The phone must be unlocked — adb
  cannot get past the PIN prompt.
- **Privacy policy URLs** are per-app pages on PunchMonkeyServer
  (`https://punchmonkeyserver.com/privacy/<app>`); see the tracker for the exact URLs.
- **Code style:** CommunityToolkit.Mvvm (`[ObservableProperty]`, `[RelayCommand]`), pages
  resolved from DI, `x:DataType` compiled bindings, `AppThemeBinding` for light/dark.
  MAUI 10: use `DisplayAlertAsync` (not `DisplayAlert`).
- **Policy deadlines apply to every app.** When a Play-policy or tooling fix lands in one repo,
  say whether the others need it and update `.claude\PLAYSTORE.md`.

## Useful references in this directory

- `RELEASES.md` — every product's versions: submitted, approved, and whether it has changed since.
- `maui_publish_to_google_play_guide.html` — step-by-step MAUI → Play publishing guide.
- `.claude\PLAYSTORE.md` — the tracker imported above (edit it, not this file, for status).
- `.claude\settings.local.json` — permission allow-list for this directory.
