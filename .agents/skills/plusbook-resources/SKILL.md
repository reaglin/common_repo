---
name: plusbook-resources
description: >-
  Researches, curates, and verifies external learning resources (websites,
  reputable YouTube videos, books, lab/topic equipment, simulations, OER,
  standards/datasheets, free software/datasets, audio/podcasts, and
  professional societies) for a PlusBook's modules, producing docs/resources.json
  and docs/RESOURCES.md for the Resources tab (W.19). Use when asked to "find
  resources for", "create resource file for", "research resources for", or
  build docs/RESOURCES.md / docs/resources.json for a PlusBook or module.
---

# PlusBook External Resources Research Workflow (`W.19`)

Use this skill when researching and documenting external learning resources for a PlusBook (a single module, a Part/module range, or an entire book) to prepare `docs/resources.json` and `docs/RESOURCES.md` for future integration into the PlusBook **Resources** tab (`W.19`).

> **Scope boundary:** This is a **research skill**. Do **not** modify PlusBook source code, lesson prose, or `content/<book>/` files. Write only `docs/resources.json` and `docs/RESOURCES.md` inside the target repository; placement into `content/<book>/resources.json` and the UI tab happens during PlusBook updates.

## 1. Sync Repo, Identify Level & Confirm Scope

1. Fetch the latest commits in the target PlusBook repository (`git fetch`, and `git pull --ff-only` if clean and behind).
2. Read the target repository's `CLAUDE.md` and `content/<book>/manifest.json` to determine:
   - `bookId` (e.g., `hsearthscience`, `manufacturing`, `circuits`) and `bookTitle`.
   - **`educationLevel`**: `Elementary` (`ES`, grades 1–5), `MiddleSchool` (`MS`, grades 6–8), `HighSchool` (`HS`, grades 9–12), or `College` (default when omitted).
   - The ordered list of `modules` in `manifest.json`.
3. Check if `docs/resources.json` or `docs/RESOURCES.md` already exists:
   - If present, preserve existing verified entries and update/add only the requested modules or refresh stale/broken links.
   - Confirm whether the user wants a **single module**, a **Part / module range**, or the **whole book** (skip `00-start-here` unless general book orientation links apply; put book-wide items in the **Whole-Book Essentials** section).

## 2. Read Each Target Module Thoroughly

Never guess topics from folder names alone. For every module in scope, read:
1. `content/<book>/modules/<nn-slug>/module.md` — capture the exact `id`, `number`, `title`, `part`, `outcomes`, and `topics`.
2. Every lesson item file (`01-*.md`, `02-*.md`, …) in that module — capture exact item `id`s (e.g., `he.m1.01`), key concepts, formulas, software/tools, standards, and **any physical equipment or apparatus mentioned in the prose**. Skip `*-module-check.md` quiz files unless they reference a specific apparatus or dataset.
3. Any lab files referenced by `lab:` frontmatter in `content/<book>/labs/` — **always inspect the `equipment:` YAML list** and procedure steps so real lab equipment is captured accurately.
4. Any referenced `content/<book>/reference/*.md` files that cite standards, tables, or instruments.

Build a short working checklist per module of:
- Core concepts & skills (mapped to item IDs)
- Visual/interactive concepts suited for external simulations or videos
- Physical/lab equipment used or mentioned
- Applicable standards, datasheets, software, datasets, or open textbooks

## 3. Research & Curate Resources (10 Approved Categories)

Follow the detailed quality, level-matching, and copyright rules in [curation-guidelines.md](./references/curation-guidelines.md).

### Approved Categories
Core 4 categories (always consider):
1. **`website`** — Websites (Wikipedia, `.edu`, `.gov`, museums, scientific agencies, established technical references).
2. **`youtube`** — YouTube videos from reputable educational/institutional publishers established **2+ years** on YouTube.
3. **`book`** — External print/digital books: Title, Author(s), Publisher, Year/Edition, **ISBN-13**, and an official book/publisher/author website link **only if the book has its own site** (**no Amazon/bookstore/affiliate links**; never copy text).
4. **`equipment`** — Lab equipment used for the module or equipment mentioned in lessons/labs, with clear description and **vendor-neutral** manufacturer or educational-supplier info links (multiple representative vendors where applicable; no single-vendor lock-in).

Additional 6 categories (include whenever they genuinely add value to the module):
5. **`simulation`** — Interactive simulations & online tools (PhET, Desmos, Falstad, GeoGebra, Wokwi, NOAA/USGS data viewers, etc.).
6. **`oer`** — Open Textbooks & OER chapters/courses (OpenStax, LibreTexts, MIT OpenCourseWare, CK-12 — free online chapters directly matching the module).
7. **`standard`** — Standards, datasheets & official manuals (NIST, OSHA, IEEE/ASME/ISO overviews, component datasheets, IRS/FASB, official technical manuals).
8. **`software`** — Free software, open-source libraries & public datasets (IDEs, CAD/EDA tools, Python/JS packages, NOAA/NASA/USGS/Kaggle/gov datasets).
9. **`audio`** — Podcasts, audio lectures & public documentaries (university lecture feeds, reputable STEM/subject podcasts, PBS/NOVA/BBC science documentaries).
10. **`organization`** — Professional societies & career guides (IEEE, ASME, ACS, GSA, AICPA, BLS Occupational Outlook Handbook, etc.).

### Curation Standards
- **Target density:** **4–10 curated resources per module** (quality over quantity — do not pad weak links just to fill every category) plus a **Whole-Book Essentials** section (typically 5–12 foundational book-wide resources).
- **Mandatory summary:** Every single resource MUST include an original, accurate 1–3 sentence `summary` explaining what the resource covers and *why* it helps the learner in that module.
- **Granularity:** Attach each resource to `scope: "book"` (Whole-Book) or `scope: "module"` (one or more module IDs in `modules[]`), and tag specific `items[]` IDs (e.g., `["he.m1.01", "he.m1.02"]`) whenever a resource aligns tightly to specific lessons so `W.19` can filter by **This Item / This Module / Whole Book**.
- **Free/open first:** Prioritize free, no-paywall, ad-light resources. Explicitly mark `cost` as `"free"`, `"freemium"`, or `"paid"` (commercial books and physical lab equipment are typically `"paid"`, though manufacturer documentation pages are free to view — mark the resource's primary cost accurately).
- **Education-level fit:** Match reading level, math prerequisites, and age/safety appropriateness strictly to the PlusBook's `educationLevel` (`Elementary`, `MiddleSchool`, `HighSchool`, or `College`).
- **Zero hallucinated links:** Use web search to find real, current pages and exact video URLs. Never construct a YouTube video ID, ISBN-13, or deep URL from memory without verifying it. Strip tracking query parameters (`utm_*`, `si`, `feature`, `pp`).

## 4. Incremental Save, Live Verification & Checkpointing (Crash-Resilient)

Because a full book can span 15–30+ modules, **do not wait until the entire book is finished to save, verify, commit, and push**. Work in small batches of **2–3 modules at a time** (plus Whole-Book Essentials first):

1. After finishing each batch (Whole-Book Essentials or 2–3 modules), immediately write/update `<TargetRepo>/docs/resources.json` following the exact JSON schema in [resources-schema.md](./references/resources-schema.md).
2. Run the bundled verification and Markdown-rendering script from the workspace root (enable outbound network access for `--check-links`):

```powershell
python C:\Users\Ron\Source\repos\.agents\skills\plusbook-resources\scripts\verify_resources.py C:\Users\Ron\Source\repos\<TargetRepo> --check-links --render-md
```

The script automatically:
- Validates JSON schema, required fields, unique resource IDs, ISBN-13 checksums, and category rules.
- Cross-checks every `modules[]` and `items[]` ID against `<TargetRepo>/content/<book>/modules/`.
- Rejects retail/bookstore URLs (Amazon, Barnes & Noble, Chegg, etc.) on `book` entries.
- Live-checks every HTTP/HTTPS URL (including `equipment` vendor URLs).
- Queries YouTube's official oEmbed endpoint for every `youtube` URL to confirm the video is live and verifies the returned title and channel name against `docs/resources.json`.
- Checks per-module resource counts against the 4–10 target window.
- Deterministically renders `<TargetRepo>/docs/RESOURCES.md` from `docs/resources.json` so the human-readable document and machine-readable JSON never drift (unresearched modules remain cleanly labeled `*Not yet researched*` in the coverage table until their batch is added).

3. **Resolve every failure** in the current batch: replace any dead (`404`/`410`), unavailable YouTube video, mismatched channel name, or invalid ID until `verify_resources.py --check-links --render-md` exits with `0` errors. If a reputable site returns HTTP `403` due to automated bot protection (common on some publisher/government WAFs), verify the URL manually via web search or browser and record a short `verificationNote` on the entry.
4. **Autosave checkpoint — commit & push this batch immediately** before starting the next 2–3 modules (see Step 5) so a sudden reboot or crash loses at most one small batch.

## 5. Commit & Push Only Research Files (Per Batch & Final)

1. Run `git status` in `<TargetRepo>` and confirm **only** `docs/resources.json` and `docs/RESOURCES.md` are staged (`git add docs/resources.json docs/RESOURCES.md` — never disturb unrelated working-tree files from other sessions).
2. Commit with a clear checkpoint message (e.g., `Add external resources research (W.19) for <BookName> (Modules 1–3)` or `Complete external resources research (W.19) for <BookName>`) and `git push` immediately.
3. At the end of the run, summarize for Ron: modules covered, total verified resources by category, checkpoint commit hashes pushed, any notable gaps (e.g., modules without physical equipment or links requiring manual WAF spot-check), and clickable links to `docs/RESOURCES.md` and `docs/resources.json`.
