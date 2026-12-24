# Common Portfolio Repository

This directory is the shared guidance and release-tracking repository for Ron Eaglin's app portfolio. The application and PlusBook repositories are separate git repositories beneath this directory and are intentionally not tracked here.

## Before Work

- Read `CLAUDE.md` first; it is the portfolio index and routing map.
- If work enters a child repository, read that repository's `CLAUDE.md` and `docs/DEVELOPMENT-PLAN.md` before inspecting or editing it.
- Read `GEMINI.md` before PlusBook audits or implementation work. Its QA reviewer mode is the default; implementation mode begins only when Ron explicitly requests implementation.
- For Android/Google Play work, read `.claude/PLAYSTORE.md` and the target app's `RELEASE.md`.
- Use Windows-style paths and PowerShell commands in this environment.

The root `.gitignore` is a whitelist. Do not add application repos, machine-local settings, credentials, or generated output unless it is intentionally part of the shared guidance in this repository.

## Repository Model

- `CLAUDE.md` defines shared routing, product names, PlusBook window rules, Store/Play release conventions, and cross-repository dependencies.
- `docs/PORTFOLIO-TRACKING.md` is the source for shared feature adoption across products. Update it when a release adds a tracked feature.
- `RELEASES.md` is the Microsoft Store and Google Play release-status ledger.
- `REVIEW_NOTES_SUMMARY.md` is the cross-repository PlusBook QA dashboard.
- `.agents/skills/` and `.claude/skills/` contain repository-specific workflows for PlusBook audits, release work, K-12 standards, and external resources.
- `AiManager\`, `LearningCore\`, and `CourseProject\` are shared dependencies; changes there can affect many child repositories.

## Validation Commands

This repository has no application build or test suite. Its only substantive standalone validator is the PlusBook resources checker:

```powershell
python C:\Users\Ron\Source\repos\.agents\skills\plusbook-resources\scripts\verify_resources.py C:\Users\Ron\Source\repos\<TargetRepo> --check-links --render-md
```

This validates `docs/resources.json`, checks live resource links and YouTube entries, and regenerates `docs/RESOURCES.md`. Run it with both flags for a complete pass. Add `--json-path` or `--md-path` only when the target uses nonstandard file locations.

Commands for child applications are repository-specific. Determine them from the target's `CLAUDE.md`, `docs/DEVELOPMENT-PLAN.md`, solution/project files, and release scripts rather than assuming they match another repo.

## Workflows and Conventions

- Shared repositories can be active in multiple sessions. Check `git status`, fetch/pull only with a clean relevant worktree, and stage only files belonging to the task. Do not use destructive checkout/reset operations.
- For child-repository audits, use the latest remote commit and preserve existing `REVIEW_NOTES.md` findings. Re-reviews add dated status lines and a Round N section rather than deleting prior findings.
- PlusBook audits write findings to `<TargetRepo>/REVIEW_NOTES.md`, update `C:\Users\Ron\Source\repos\REVIEW_NOTES_SUMMARY.md`, and commit/push only the review report unless Ron explicitly requests implementation.
- For implementation work, use a dedicated feature branch, follow the target repo's plan and handoff documents, run that repo's full tests, update its plan status and handoff, and stage only its own files.
- Use these human handoff phrases for the standard High School PlusBook workflow; replace `<BookName>` with the product's code name, e.g. `HSEarthScience`:
  - `Begin <BookName>+` — Antigravity with Neon creates the standards-grounded first draft.
  - `Complete <BookName>+` — Claude Opus 5.5 develops the draft against the verified standards and shared PlusBook requirements. Ron then checks that topics make sense between the first draft and this version; do not advance until he has had that review.
  - `Audit <BookName>+` and `Research <BookName>+` — Antigravity runs the separate audit and links/resources research stages (using Neon for research).
  - `Prepare final <BookName>+` — Claude Opus incorporates the audit, research, and Ron's feedback, then produces the final implementation and a manual-test version. Ron performs the manual test before the publish handoff.
  - `Publish <BookName>+` — Claude Opus prepares the Store release handoff and tracks release status. Ron runs WACK, uploads the `.msixupload` to Windows Partner Center, and performs the final app submission. After certification, Ron informs both AIs so Claude Opus can update version and release records.
  Ron may hand-test at any stage. Treat audit findings, resource research, and hand-test feedback as inputs to resolve and verify, not as already implemented changes.
- Gate every AI handoff: the completing session records its status in the target repo's `docs/AI-WORKFLOW.md`, including the date, model/tool, instruction given, files/results produced, and any blockers. Copilot reads that entry and independently verifies the claimed repo changes (and relevant checks) before preparing the next model's instructions. If a claim cannot be verified, record it as unverified and pause the handoff; do not treat the other session's report as proof. Preserve the back-and-forth history rather than overwriting earlier stage entries.
- For the Store handoff, Ron runs WACK, uploads the `.msixupload` package to Windows Partner Center, and performs the final app submission. Do not claim these steps are complete before Ron confirms them. When certification completes, Ron informs both AIs; Claude Opus then tracks the version and updates `RELEASES.md` and the relevant repository/site release records.
- PlusBook releases are coordinated across the book repo, Partner Center, `SoftwarePlus\`, `RELEASES.md`, `apps.json`, and the Store/Privacy pages. Read `.claude/skills/plusbook-release/SKILL.md` and the book's `docs/release/STORE-SUBMISSION.md` before release work.
- Store and Play release sessions must update `RELEASES.md` and keep the previous submitted version marked superseded when a new version becomes live.
- The name in front of users may differ from the code name or package identity (for example, reserved "+" names). Do not rename folders, namespaces, assembly names, package IDs, or save locations solely to match a public name.
- WPF Store apps generally target .NET 10/Windows 10.0.19041.0 conventions; MAUI Play apps generally target `net10.0-android`, API 36, JDK 17, and require release-signed APK/AAB device smoke testing. Verify exact targets in the child repo before building.
