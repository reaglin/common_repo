# Brief: one college PlusBook to 3.5.0 on Learning Core 3.6.1 (own window)

You move **one** college PlusBook (WPF/.NET 10, its own `MainWindow`) to its **3.5.0** release on Learning Core **3.6.1** (packed in
`C:\nuget-local`). The pilot, ManufacturingFundamentals+ (`C:\Users\Ron\Source\repos\ManufacturingFundamentalsPlus`, commits
`1d67410` and `ba337c9`, file `src/Manufacturing.App/MainWindow.Flow.cs`, tests `tests/Manufacturing.App.Tests/FlowTests.cs`), is
the worked example: read it.

## Read first

The book's `CLAUDE.md`, `docs/DEVELOPMENT-PLAN.md` and `docs/COLLEGE-REVIEW.md` (Astra's review, merged); the recipe
`C:\Users\Ron\Source\repos\LearningCore\docs\OWN-WINDOW-3.5.md` (follow it); the parts' source in `LearningCore\src\Learning.Wpf\Shell\`
(`LearningTabs.cs`, `ContributedStrip.cs`), `src\Learning.Wpf\StoreRedeem.cs`, `FeedbackPanel.cs`, `ContributionsFeed.cs`,
`src\Learning.Core\Content\ContributionCatalog.cs`; the shared plan `C:\Users\Ron\Source\repos\docs\COLLEGE-35-PLAN.md`.

## Rules that always hold

- **No window or keystroke on Ron's desktop.** Before running any test, make every window a test opens off-screen
  (`WindowStartupLocation = Manual, Left = -32000, Top = -32000, ShowInTaskbar = false, ShowActivated = false`); some books still
  have tests that open on screen. Render screenshots off-screen (RenderTargetBitmap). Never start the app normally.
- Never mark ✅ (only Ron). Plan marks: ⚠️ with what was done and what Ron must do.
- Generated content: change the generators in `tools/` and regenerate; never hand-edit generated files.
- Commit only this repo's files, end the message with
  ```
  Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
  Claude-Session: https://claude.ai/code/session_01XWuXexoxz2ErRM9Qm3KYhi
  ```
  and push with `git -c credential.helper= -c credential.helper='!gh auth git-credential' push origin <branch>`.
- Don't touch other repos, Learning Core or SoftwarePlus; don't deploy. If the Learning Core parts need a change, stop and report it.
- If something needs a judgement only Ron can make, don't guess: finish the rest and report it.

## Steps

1. **Versions:** `python C:\Users\Ron\Source\repos\docs\plusbook35-tools\move35.py <repo> 3.5.0 3.6.1` (book version, core,
   manifest, bundled contributions.json). Check what it printed.
2. **Wire the 3.5 parts into the window** per OWN-WINDOW-3.5.md, as the pilot did: tab order and groups, Next/Previous with an
   `ITopicFlow` over the book's own path (`TopicWord` = the book's word), Ctrl+1–5 by tab name in the new order (and every tooltip,
   footer and help text that names them), contributions (bundled + live; Learn/Laboratory/Review appended; a `ContributedStrip`
   under the Example and the Exercise; the empty-Laboratory line; a contributed step drops its "nothing here" marker), the Feedback
   tab with `FeedbackPanel` (Contribute…) refreshed on every tab change, and — if the book sells a Part — the promotional-code
   button (`StoreRedeem`) beside Unlock if it does not have one. Every tab's words fit at 1280 × 720 (check a rendered PNG).
   Update Start here / help text that describes the tabs or Next.
3. **Release findings** (Astra's strict list, in the book's COLLEGE-REVIEW.md and `C:\Users\Ron\Source\repos\CODEX_REVIEW\College\<repo>.finalstrict`):
   - Modules `status: draft` → `ready` (Ron 2026-12-16).
   - Shared Example/Exercise task IDs: inspect the generated pairs first; where the student would see the same problem in the
     Example and the Exercise, give the exercise its own seed or problem; where the IDs match but the problems differ, change the
     ID only. Never change an item or question ID a progress file already holds (they are stable once published).
   - "No module-check question" for an outcome: add a question to the module check, unless the outcome is assessed in a lab or is
     optional — then record that in the outcome map / plan instead.
   - Answer-length bias: rewrite distractors so the right answer is not usually the longest, each a plausible student mistake.
   The aim is `Learning.Cli check content/<folder> --strict` at **0 problems**.
   - **Resource licences:** check each OpenStax (and other open textbook) title's licence in the book's `resources.json` against the
     title's own preface page (some OpenStax books are CC BY 4.0, others CC BY-NC-SA 4.0: CollegeAlgebra+ had 61 entries wrong,
     2026-12-16). Fix both catalogs (`content/<folder>/resources.json`, `docs/resources.json`) and `docs/RESOURCES.md` with a targeted
     text change (don't reformat the JSON).
4. **Tests:** the book's own, plus new ones like the pilot's `FlowTests` (tab order and groups, Ctrl+3/4, Next through a topic into
   the next and Previous back, a contributed example in the strip from a test catalog, the Contribute address with `item=` and
   `tab=`, the tabs inside the control at 1280 × 720).
5. **Gates:** `dotnet build` (0 warnings), `dotnet test` (all, whole suite at the end), `bash C:/Users/Ron/Source/repos/docs/plusbook35-tools/gates.sh .`.
6. **Docs:** `python C:\Users\Ron\Source\repos\docs\plusbook35-tools\docs35.py <repo> "<Book+>" 3.5.0 3.6.1 <review.txt> -`
   (review.txt: one sentence for plan row C.35 — your review of Astra's college review: what you checked and found). Check the result
   reads right for this book. Add a plan row for Astra's learner-activity idea for this book (`C:\Users\Ron\Source\repos\CODEX_REVIEW\CODEX_SUGGESTIONS_COLLEGE.md`)
   marked "For later (Ron 2026-12-16)".
6b. **Splash art from Neon** (Ron, 2026-12-16): `python C:\Users\Ron\Source\repos\docs\plusbook35-tools\neon_splash.py <RepoFolder>`.
   If `Neon_Images\<RepoFolder>-splash.png` exists it becomes the book's splash (960 × 540) and `-splash-art.png` the Store hero
   image (`store/images/HeroImage-1920x1080.png`); do what it lists under "Still to do" (a generator that would draw over the splash,
   a test pinning the old size: change it to 960 × 540 and about 1 MB). Neon finished all 18 college books' art on 2026-12-16, so every
   book gets it. A book with no splash resource yet adds one the way ManufacturingFundamentalsPlus does (`App.xaml.cs` Splash.Show,
   closed on the first window's ContentRendered and before any start-up error dialog; csproj `<Resource Include="Images/splash.png" />`;
   SplashTests: resource present, 960 × 540, under about 1 MB; no test calls Splash.Show) and plan row W.15 ⚠️. Add a hand-test step.
6c. **Lessons from the first nine books** (2026-12-16):
   - A window whose position a test checks: Windows clamps positions at about -16384, so such a test uses -15000 (Accounting+). Check
     old `PlusBookRulesTests`/`ReadinessTests` for tool windows placed at (0,0) or on a 0,0 work area: move them off the desktop.
   - Shared Example/Exercise IDs where the problem space is small: the Exercise must never set a problem the learner was shown as
     an Example (Accounting+ redraws up to 50 times); `examplesAndExercisesDrawDifferentProblems` only quiets the gate, it proves nothing.
   - If Astra hand-edited generated files, fold the edits into the generators before regenerating (HumanAnatomy+, AppliedDatabase+).
   - Write files with the repo's own line endings (docs35.py writes LF; a CRLF repo keeps CRLF).
7. **UX review:** run the `ux-reviewer` agent on the window's changed screens; fix what is clearly right; report the rest.
8. **Hand-test copy:** `dotnet publish src/<App>/<App>.csproj -c Release -o <scratch folder>`, then replace `manual-test\` with it
   (Ron: the copy lives in `manual-test\` itself, no `latest`; keep a `trials\` folder or similar the book ships beside it, rebuilt if
   it has one). If the app is running, don't touch it and say so. Fix docs or scripts that say `manual-test\latest`.
9. **Commit and push.**

## Report

What changed in the window (briefly); test counts; the strict gate's count before and after, by kind; screenshots rendered (paths);
the hand-test exe path and version; UX findings fixed and left; anything for Ron; any change the recipe or the Learning Core parts
should get.
