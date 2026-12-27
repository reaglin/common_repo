# Rules every program follows (and the website, and the MAUI apps)

Moved out of the root `CLAUDE.md` on 2026-12-17, word for word (Ron: the root file routes; the rules live here). Each rule's
full wording and the table of which program has it: `docs/PORTFOLIO-TRACKING.md`. PlusBooks also follow
`docs/PLUSBOOK-RULES.md`.

## Every program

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
- **Splash screen with the softwareplus.ai ad** (Ron, 2026-12-27): every program that is not a PlusBook gets one with its next
  release, to promote all the programs. The program on top; below, the same softwareplus.ai band with six products suited to its
  audience. Shown **at least 3 seconds; never when a file was double-clicked** (Ron). **Not BMPFast Plus**: it stays as it is, with softwareplus.ai in its About window. Pictures:
  `docs/program-splash/` (`programs.json` holds each program's words and six products; `make_program_splash.py` draws them).
  Layout and icon choices approved by Ron 2026-12-27. Code model: `GamifyPlus\src\GamifyPlus.App\ProgramSplash.cs` (WPF); the WinForms
  programs (CourseBuilder+, Assessment+, SEAGit) use `docs/program-splash/ProgramSplash.WinForms.cs`. **In the code of all 13 programs since 2026-12-27**;
  each goes out with its next release. Not LMS-2-Website: a new program will replace it.
- **Help ▸ Check for a new version…** via `Windows.Services.Store` (target `net10.0-windows10.0.19041.0`; model:
  `AccessibilityPlus\...\StoreUpdates.cs`).
- **Help ▸ Send feedback…** opens `https://softwareplus.ai/feedback/?program=<folder>&version=<x.y.z>` (PlusBooks add
  `&module=<m>.<i>`). At the start of each round, read the program's items marked Implement in the inbox and add them to its
  plan (F.2). **The release that adds it also adds "Feedback you send" to the program's privacy page** (F.3).
- **Announcement emails:** model `BMPFast_2\docs\release\announcement-mailchimp.html` (MailChimp code block, coloured
  sections, the links block as the main call to action).

## The website SoftwarePlus.ai (`SoftwarePlus\`)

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

## The MAUI (Android) apps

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
