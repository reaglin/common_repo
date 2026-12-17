# Portfolio tracking: which program has which shared feature

The per-program tables that used to sit in `CLAUDE.md` (moved 2026-12-09, word for word). The rules themselves are summarised in `docs/PROGRAM-RULES.md` and `docs/PLUSBOOK-RULES.md` (moved out of `CLAUDE.md` 2026-12-17); the full wording of each decision is here with its table. **Keep these tables up to date here**: a session that moves a program to a new AI Manager, ships About links, Check for a new version, Send feedback, W.13, or renames a program updates its row in this file.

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

