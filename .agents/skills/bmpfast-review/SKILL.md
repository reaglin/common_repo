---
name: bmpfast-review
description: Performs a 4-pillar QA, UI/UX, and v1-vs-v2 calculation parity & methods review of BMPFast (BMPTrains) and BMPFast Plus (BMPFast_V2), writing REVIEW_NOTES.md.
---

# BMPFast & BMPFast Plus Review Workflow

Use this skill when asked to review **BMPFast (v1)** (`C:\Users\Ron\Source\repos\BMPTrains`, WinForms / .NET Framework 4.8) and/or **BMPFast Plus (v2)** (`C:\Users\Ron\Source\repos\BMPFast_V2`, WPF / .NET 10).

> **Standing Rules:**
> - **Never modify source code, calculation engines, or test baselines directly.** Only write (and, when requested, commit/push) `REVIEW_NOTES.md`.
> - **Always review the latest version.** Pull/verify the latest remote commits in both repositories before starting any audit.
> - **Stop and ask for clarification** whenever tooling, license/secret files, target scope, or expected method behavior is unclear.

---

## 0. Freshness & Tooling Preflight

1. **Sync to latest commits:**
   - In both `BMPTrains` and `BMPFast_V2` (and `SoftwarePlus` if comparing published sample problems), check `git status` and `git fetch` / `git pull --ff-only` (if working tree is clean) so the audit always runs against the latest remote commits. Record the exact commit hashes and versions in `REVIEW_NOTES.md`.
   - If either repo has uncommitted local changes or diverges from remote, stop and ask the user before proceeding.
2. **Check for existing `REVIEW_NOTES.md` (Round 1 vs. Round N re-review):**
   - **If `REVIEW_NOTES.md` does NOT exist (Round 1):** Perform the full 4-pillar review across Sections 1–4.
   - **If `REVIEW_NOTES.md` ALREADY exists (Round N):** Default to an incremental re-review (unless the user requests another full 4-pillar audit):
     - Read the existing `REVIEW_NOTES.md` and note the last reviewed commit hash(es).
     - Re-verify every prior open or partially fixed issue against the latest code, engine calculations, parity baselines, tests, and live UI screenshots.
     - Inspect commits and files changed since the last reviewed commit (`git log <last-commit>..HEAD --stat`) and test affected areas for regressions or newly introduced bugs.
3. **Verify required toolchains:**
   - **BMPFast Plus (v2):** `.NET 10 SDK` (`dotnet`), `Python 3`, PowerShell UI Automation (`tools/tour-window.ps1`, `tools/tour-phases.ps1`).
   - **BMPFast (v1):** `MSBuild` (Visual Studio / Build Tools 2022) + `.NET Framework 4.8 Targeting Pack` + `BMPTrains 2020\LicenseSecrets.cs` (gitignored) — *or* a pre-built v1 `BMPFast.exe` binary if v1 is not compiled locally.
   - If v1 build tools or `LicenseSecrets.cs` are missing, report exactly what is absent and ask whether to install them, point to an existing `BMPFast.exe`, or run a v2 + static-v1 comparison round.

---

## 1. Context, Architecture & Sync Audit (`[CODE]`)

- Read `BMPFast_V2/CLAUDE.md`, `docs/DEVELOPMENT-PLAN.md`, `docs/METHODS.md`, `docs/V1-SYNC.md`, `docs/MANUAL-TESTING.md`, `docs/release/RELEASE-CHECKS.md`, and `BMPTrains/CLAUDE.md`.
- **Engine Sync Check:** Compare `BMPTrains/BMPTrains 2020/DomainCode/` against `BMPFast_V2/src/BmpFast.Engine/` and `docs/V1-SYNC.md` to detect unlogged drift, missing v1 bug fixes, or unintended divergences.
- **Code & Architecture Inspection:**
  - Verify `BmpFast.Core` has zero UI references (`ArchitectureTests`).
  - Inspect error handling, null/edge-case guards, thread-safety around `EngineScope` / `Globals.Project`, file I/O (`.bmpt` import, `.bmpf` zip/XML save/recovery), licensing/offline deactivation, memory/event/timer leaks, and MSIX/installer packaging.

---

## 2. UI & UX Review (`[UI/UX]`)

- **BMPFast Plus (v2):**
  - Build/publish a scratch/hand-test binary or run `dotnet build BmpFast.sln` and capture live screenshots using `tools/tour-window.ps1` and `tools/tour-phases.ps1` (UI Automation + `PrintWindow`, never raw keystrokes or desktop grabs) at both standard `1280 × 720` and maximized sizes.
  - Visually inspect every captured screen in **licensed edit mode** (only licensed testing needs to be reviewed): General Site Info, Catchments, Treatments (Entry / Sizing / Cost / Plots / Report / Help tabs), BMPs in Series, Routing Diagram (drag-and-drop & compare routings), Calculators, Media Mix Library, Cost Database, About, and Export/Print dialogs.
- **BMPFast (v1) (when runnable):**
  - Capture key WinForms screens (Main form, Catchment, Treatment worksheets, Routing, Reports, Calculators, License) and inspect for DPI scaling issues, control clipping, validation UX, and parity of labels/units/warnings with v2.
- Check alignment, text clipping/truncation, scrollbars, contrast/readability, tooltips, access keys, keyboard navigation, and adherence to shared UX standards (`USABILITY-CHECKLIST.md` where applicable).

---

## 3. Calculation Parity, Methods & Domain Verification (`[CALC/PARITY]`)

*(In Round 1, establish the baseline using the automated suites and static/hand verification; in Round 2+, expand into systematic v1-vs-v2 output and methodology comparisons.)*

- **Automated Test Suites:**
  - Run `dotnet test BmpFast.sln` in `BMPFast_V2` (`BmpFast.Tests` including `Parity`, plus `BmpFast.V1Tests`).
  - When v1 build tools are available, run `dotnet test BMPFastTesting/BMPFastTesting.csproj` in `BMPTrains` and verify `tests/V1Oracle` snapshots match the current `BMPTrains` commit.
  - Run `python tools/examples_v2/release_check.py` (read-only/dry check or against `SoftwarePlus` baselines) to verify published sample problems match without unexplained drift.
- **Side-by-Side v1 vs. v2 Output & Method Comparison:**
  - Run shared `.bmpt` test projects and sample problems through both v1 and v2 (in v1-default mode and in v2-default mode).
  - Verify **Parity First:** under v1 method settings, all numerical outputs match v1 within documented tolerances (`1e-9` internal parity / `1e-6` published sample checks). Flag any unexplained shift as `[CRITICAL]`.
  - Verify **Documented Method Divergences (`docs/METHODS.md` M1–M14+):** independently recalculate key formulas (ERP Applicant's Handbook Vol. I Sec. 9 & App. M–O, Eq. 9-1 to 9-5, Wanielista retention/detention series equations, Tree Well storage, littoral credit, plant credit, filter-in-series, ROC/CN/EMC tables) in Python, confirm each selectable method matches its stated basis, and verify that Reports, Equations, Help, and Import Notes clearly disclose which method ran.
  - Check **Report Completeness:** confirm v2 reports (Summary, Complete, Treatment, Routing, Cost, AHVI Compliance) carry every input/output parameter shown in v1 reports (Decision D11) and reconcile mass/volume balances without mutating project state.

---

## 4. Interactive Features, Workflows & Edge Cases (`[FEATURE]`)

- Test end-to-end engineering workflows:
  - Opening v1 `.bmpt` files (verifying the original `.bmpt` is never modified, legacy land-use names/EMCs survive, Delay Time is dropped with a clear note, and saving produces valid `.bmpf`).
  - Multiple treatments of the same type on one catchment, BMPs in Series (up to 4), multiple Catchment Routings compared side by side, independent-strand overrides, and saved Calculators.
  - Undo/Redo, crash recovery, recent files, shared `%AppData%\BMPFast\` Media Mix & Cost Database isolation/compatibility with v1, and `Help ▸ Send feedback…` / web help links.
  - Boundary and invalid inputs: zero/negative areas, CN 30–100 (especially CN > 80 / 98 at low depth), 0% / 100% DCIA, extreme slopes (> 6% / > 20%), zero-TN / TP-only User Defined BMPs, cyclic routing attempts, and empty/corrupt project files.

---

## 5. Output Format (`REVIEW_NOTES.md`)

Write clean, dated audit reports in each repository's own directory:
- `BMPTrains/REVIEW_NOTES.md` — BMPFast (v1) findings.
- `BMPFast_V2/REVIEW_NOTES.md` — BMPFast Plus (v2) findings **plus** the v1-vs-v2 calculation parity & method comparison analysis.

**When `REVIEW_NOTES.md` already exists (Round N re-review):**
- Preserve all prior findings verbatim; do **not** delete existing items.
- Add an inline status bullet under each prior open or partially fixed item:
  `- **Status (Round N, YYYY-MM-DD, `<commit>`):** [FIXED] / [PARTIALLY FIXED] / [STILL OPEN] — brief verification evidence.`
- Append a new `## Round N Review (YYYY-MM-DD, commit `<hash>`)` section at the **end** of `REVIEW_NOTES.md` with:
  1. A concise **Re-Verification & Test/Parity Summary** (counts fixed, partially fixed, still open, and new; current commits and test results).
  2. Any **new issues** discovered in Round N (grouped by `### Critical`, `### Major`, `### Minor` in the exact bullet format below).

Commit and push each `REVIEW_NOTES.md` to its respective repository once verified, and update `C:\Users\Ron\Source\repos\REVIEW_NOTES_SUMMARY.md` (mark verified items `[x]` with date/commit or `[~]`, update dashboard counts, `Last Reviewed`, `Report Commit`, `Skill / Round`, `Open / Total`, cross-repo patterns, and append newly discovered Round N items to the repo's itemized checklist). Group findings by severity (`[CRITICAL]`, `[MAJOR]`, `[MINOR]`) and tag each item with `[CODE]`, `[UI/UX]`, `[CALC/PARITY]`, or `[FEATURE]`:

```markdown
- **[SEVERITY] [CATEGORY] Short Title**
  - **Location:** Exact file path and line range, form/screen name, or test project/method ID.
  - **Observed Behavior:** Exact discrepancy (include v1 vs. v2 numerical comparison, formula check, UI clipping details, or reproduction steps).
  - **Actionable Fix:** Clear, specific instruction for the developer to resolve or document the issue.
```

Include a **Test & Parity Summary** at the top (commits audited, test pass/fail counts, v1 vs. v2 parity matrix, and any environment/tooling limitations). Summarize the top Critical/Major findings in your final response with clickable file links.
