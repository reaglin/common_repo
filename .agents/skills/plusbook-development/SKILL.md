---
name: plusbook-development
description: Plans a new PlusBook (Phase 0) from Florida Course Repository guides and Learning Core 3.x standards through an interactive approval loop with Ron, producing a Claude-ready handoff package and audit plan.
---

# PlusBook Development & Planning Workflow (Phase 0 → Handoff → Audit)

Use this skill when Ron asks to plan a new PlusBook (e.g., `ArtificialIntelligence+`) or establish the Phase 0 architecture before handing implementation to Claude Code and running `plusbook-audit` afterward.

## 1. Portfolio & Architecture Sync

Before surveying courses or designing modules:
1. Read `C:\Users\Ron\Source\repos\CLAUDE.md` for current priorities, existing PlusBooks, and shared rules (every Learning Core 3.x release is numbered `3.x.x.x`).
2. Read the canonical Learning Core design docs in `C:\Users\Ron\Source\repos\LearningCore\docs\`:
   - `NEW-PLUSBOOK-FLOW.md` (agent flow, dual UX + subject reviews, accuracy-before-coverage)
   - `GROWING-A-PLUSBOOK.md` (numbering-gap rule, permanent item IDs, bundles, `G1`–`G7`)
   - `PLUSBOOK-FEATURES.md` (window rules `W.1`–`W.17`, tabs, Tools, Print, Outcome Map, ScreenFit, Splash, Feedback)
   - `OUTCOME-MAP.md` (outcome-map JSON schema and unique 2-letter book codes)
3. Inspect the newest Learning Core 3.x PlusBook's `docs/` (e.g., `ManufacturingFundamentalsPlus/docs/`) as the structural template (`PLAN.md`, `LEARNING-PATH.md`, `DEVELOPMENT-PLAN.md`, `REVIEW-LIST.md`, `sources/COURSE-SURVEY.md`, `CLAUDE.md`).
4. Check which `LearningCore` packages can be reused directly (`Learning.Core`, `Learning.Wpf`, `Learning.PlusBook`, `Learning.Reports.Pdf`, `Learning.Python`, `Learning.Mathematics*`, `Learning.Quantities`, `Learning.Bench`, `Eaglin.AiManager`) and identify sibling PlusBooks for clean boundaries (no duplicate coverage; cross-link instead).

## 2. Curriculum Standards Survey & Guide Collection

- **College PlusBooks (no prefix — undergraduate & graduate):**
  1. Fetch the target prefix listing on `https://floridacourserepo.com/browse/<discipline>/<prefix>` (and any related prefixes or FLDOE frameworks if applicable).
  2. Inventory every course under the prefix:
     - Course code, title, credits, number of Florida institutions offering it, division level (1000–2000 A.S./lower vs. 3000–4000 B.S./upper vs. graduate), and guide status (`View Guide` vs. `Request Guide`).
  3. Download and read **every relevant published curriculum guide** (`/courses/<code>/guide`) word for word:
     - Record required outcomes, optional outcomes, major topics, prerequisites, participating institutions, guide version/date, and recommended public/open references.
  4. Identify **high-enrollment courses missing guides** (especially courses offered at 2+ colleges or core to an A.S./B.S. sequence) so Ron can request them on `floridacourserepo.com` — or so Claude Code can request them via **Claude for Chrome** (respecting the site's 5/hour request limit; guide generation runs daily at 4 AM, and Ron can manually trigger generation).
  5. Ask whether Ron has Daytona State Master Course Descriptions (MCDs), course websites (`reaglin.github.io`), or FLDOE frameworks to include alongside the guides.
- **K–12 PlusBooks (`ES` Elementary 1–5, `MS` Middle School 6–8, `HS` High School 9–12):**
  - Run the **`k12-state-standards`** skill (`.agents/skills/k12-state-standards/SKILL.md`) to collect and document all 50-state + DC standards (national anchors such as NGSS/CCSS plus major state-specific frameworks), produce `docs/standards/STATE-STANDARDS-SURVEY.md` and `STANDARDS-CROSSWALK.md`, and plan `content/<book>/standards-map.json` + the dedicated **Standards** tab (`W.18`) and **Education Level** metadata.
  - **K–12 Visual & Interactive Audit (Mandatory, Ron 2026-12-10):** K–12 PlusBooks require significantly more visual diagrams and interactive examples than college books. For **every module**, explicitly inventory: (a) **non-interactive labeled diagrams/images** to embed inside the **Learn** tab (e.g., wavelength-to-color spectrum, cross-sections, cycles, labeled apparatus), and (b) **interactive visualizers** to place in the **Example** tab (e.g., Doppler red/blue shift showing live wavelength compression/stretching for both light and sound when moving toward vs. away). Include this per-module visual inventory in `docs/LEARNING-PATH.md` and `docs/PLAN.md`.

## 3. Interactive Scope & Architecture Design (STOP & WAIT FOR RON)

**The planning phase is interactive.** Do **not** lock in the repository or write final Phase 0 files until Ron reviews the survey and answers all open design questions.

Propose and confirm with Ron:
1. **Parts (1–6 logical Parts):** Group the surveyed courses into 1–6 coherent Parts with plain titles (no course codes in Part titles). Apply the **numbering-gap rule** — each Part occupies a block of 20 modules (`1–19` + capstone/lab final `20`; `21–39` + `40`; `41–59` + `60`; …; `Module 0` is `Start here`), leaving room to add modules later without renumbering.
2. **Scope & Boundaries:** Confirm which division levels (lower-division A.S., upper-division B.S., or both) and domain electives stay in vs. out, and define explicit boundaries with sibling PlusBooks (e.g., `PythonProgramming+`, `DataStructures+`, `Statistics+`, `CollegeAlgebra+`, `CollegeCalculus+`).
3. **Missing Guides & Local Sources:** Present the prioritized list of courses without guides to request on `floridacourserepo.com`, plus ask for any Daytona State MCDs or course materials.
4. **Pricing & Release Scope:** Confirm free vs. Part I free + $14.99 add-on Parts (`PAID-PARTS.md`), and whether 3.0.0.0 ships Part I first or multiple/all Parts.
5. **The Subject's Half (Benches, Checkers & Free Tools):** Propose what the learner *does* beyond reading — interactive benches, graders with named mistakes, offline-first execution, reused `LearningCore` engines (`Learning.Python`, `Learning.Mathematics`, etc.), optional `Eaglin.AiManager` integration, and standalone no-PIN **Tools**.
6. **Pilot Module:** Propose one pilot module (the most-taught core skill exercising the signature bench) to build and review first before batch-writing the rest.
7. **Naming, Identity & Reviewers:** Confirm display name (`<Name>+`), repo folder (`<Name>Plus`), unique 2-letter code (`<xx>`), result prefix (`<XX>1`), progress extension (`.<xx>progress`), protocol (`plusbook-<xx>://`), site folder (`softwareplus.ai/<folder>`), Partner Center name reservation status, and target faculty reviewers.

Always provide a **recommended default** for each question so Ron can approve quickly or override specific points. Wait for Ron's replies before proceeding to Step 4.

## 4. Write the Phase 0 Handoff Package (for Claude Code)

Once Ron answers the open questions and approves the scope (and any newly requested guides are fetched if available), create the repository folder `C:\Users\Ron\Source\repos\<Name>Plus\` (initialized with `git init` if new) containing:

1. **`docs/sources/COURSE-SURVEY.md` & `docs/sources/<CODE>.md`:**
   - Complete course inventory table (all surveyed courses, institutions, credits, guide status, guide requests) and clean Markdown copies of every read guide with source URL and date.
2. **`docs/PLAN.md`:**
   - Executive summary, Parts-to-courses table, why this shape, boundaries table with sibling PlusBooks (`D5`), approved sources & copyright/licensing table (`D2`, `D6`: original words only, no textbook copying, no vendor lock-in `D4`, public-domain/cited standards), "What the learner does" (every interactive bench, checker rule, and free Tool), numbered Decisions (`D1`–`D22+` recording Ron's answers and dates), target `.slnx` / `.Core` / `.Wpf` / `.App` architecture on **Learning Core 3.x**, and Risks & mitigations.
3. **`docs/LEARNING-PATH.md`:**
   - Reading guide & course-code legend, `Start here (Module 0)`, and every Part with its complete Module table (numbered in blocks of 20 with lab/capstone finals at `20, 40, 60, ...`), topic breakdown per module, `Lab:` benches, `(optional)` / `(advanced)` tags, pilot marker `★`, source course codes, and `→ SiblingBook` links.
4. **`docs/DEVELOPMENT-PLAN.md`:**
   - Standing rules (`R.1`–`R.2`), first-version portfolio rules (`F.1`–`F.7`, `W.1`–`W.17` on Learning Core 3.x, `3.0.0.0` versioning, `learning-cli check --strict` release gate at 0, Dark/High Contrast theme compatibility on custom benches, `Your course` filtering parity), free Tools table (`T.1`–`T.N`), and phased roadmap:
     - **Phase 0:** Plan & course survey (done upon Ron's sign-off)
     - **Phase 1:** Engine trial (`<Name>.Core`, `<Name>.Wpf`, check set, Python cross-check, trial exe + UX/subject review)
     - **Phase 2:** Learning Core 3.x window shell, Start here (Module 0), initial Tools, splash (`W.15`), `1280 × 720` screen-fit tests (`W.14`)
     - **Phase 3:** Pilot module ★ in full, `docs/WRITERS-BRIEF.md`, `tools/make_outcomes.py` (`W.13` + where-met codes), `docs/LINKS.md` (`F.7`)
     - **Phases 4–N:** Each Part written in batches of 3–6 modules with parallel **subject-accuracy** + **UX** reviews fixed per batch, plus Ron's hand-test rounds
     - **Release Phase:** Strict release gate at 0, `plusbook-audit` independent QA pass, Store packaging (`3.0.0.0`), privacy & site pages, WACK, submission
5. **`docs/REVIEW-LIST.md`:**
   - Running tracker of open decisions, pending guide requests, and reviewer questions.
6. **`CLAUDE.md`:**
   - Concise repo entry point for Claude Code (what the book is, Parts, Store identity placeholders/values, Phase 0 status, build/test/content-tool commands, standing PlusBook rules).
7. **Portfolio registration (only with Ron's approval):**
   - Note the new 2-letter book code for `LearningCore/docs/OUTCOME-MAP.md` and the 1-line index entry for root `CLAUDE.md`.

Present the completed Phase 0 plan to Ron for final review and comments before handing it to Claude Code.

## 5. Handoff & Post-Build Verification Loop

1. **Claude Code implementation:** Claude Code builds Phases 1–N from `CLAUDE.md` and `docs/DEVELOPMENT-PLAN.md`, updating status markers (`⚠️` / `✅`) and running dual UX + subject reviews per batch.
2. **Independent QA Audit:** When Claude completes a major milestone or release candidate, run the **`plusbook-audit`** skill to perform a full 4-pillar QA audit (Code, UI/UX + `1280 × 720` screenshots + Reading Themes, Content/Math/Domain Accuracy, Interactive Flows), write `REVIEW_NOTES.md`, and update `REVIEW_NOTES_SUMMARY.md`.
3. **Re-review:** After Claude addresses `REVIEW_NOTES.md`, run incremental Round N re-reviews until Critical/Major findings are cleared for Store submission.
