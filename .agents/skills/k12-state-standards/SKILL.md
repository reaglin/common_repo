---
name: k12-state-standards
description: >-
  Discovers, collects, normalizes, and documents all US state K–12 curriculum
  standards (plus national anchors such as NGSS and CCSS) for an Elementary
  (ES, grades 1–5), Middle School (MS, grades 6–8), or High School (HS, grades
  9–12) PlusBook, producing a 50-state survey, crosswalk, and machine-readable
  standards-map.json for the PlusBook Standards tab (W.18).
---

# K–12 State Standards Discovery & Mapping Workflow

Use this skill when planning or building any K–12 PlusBook (`ES`, `MS`, or `HS` prefix) so the book's scope, learning path, assessments, and interactive **Standards** tab (`W.18`) are grounded in verified US state standards across all 50 states and the District of Columbia.

## 1. Establish Level, Subject & National Anchor

1. Confirm the PlusBook's **education level** and prefix per `C:\Users\Ron\Source\repos\CLAUDE.md`:
   - `ES` — Elementary (grades 1–5)
   - `MS` — Middle School (grades 6–8)
   - `HS` — High School (grades 9–12)
2. Identify the **national anchor framework** for the subject:
   - **Science** → Next Generation Science Standards (**NGSS**) and the NRC *Framework for K–12 Science Education* (see [us-state-science-standards.md](./references/us-state-science-standards.md)).
   - **Mathematics** → Common Core State Standards for Mathematics (**CCSS-M**).
   - **English Language Arts** → Common Core State Standards for ELA (**CCSS-ELA**).
   - **Computer Science / Engineering / CTE** → CSTA K–12 CS Standards / ITEEA STEL / Advance CTE.
   - **Social Studies** → NCSS C3 Framework.

## 2. Classify All 50 States + DC into Three Tiers

Never guess state adoption status or code identifiers. Verify current official state agency publications via web search and sort all **51 jurisdictions (50 states + DC)** into three tiers:

1. **Tier 1 — Direct National-Anchor Adopters:** Jurisdictions that officially adopted the national anchor (e.g., 20 NGSS states + DC). One canonical mapping covers all Tier 1 jurisdictions automatically (plus any state-specific clarifications or environmental principles, e.g., California EP&Cs).
2. **Tier 2 — Framework-Adapted States:** Jurisdictions that wrote state-named standards grounded in the same national framework (e.g., 24 NRC-Framework science states such as NY NYSSLS, GA GSE, MA STE, CO, MN, UT, TN, AL, AZ, SC, etc.). Record each state's official standard name, adoption year, URL, and **any state-specific additions** (e.g., NY's `HS-ESS1-7` and `HS-ESS2-8`).
3. **Tier 3 — Independent State Frameworks (Full Code-Level Collection Required):** Major states with independent coding and/or distinct topic requirements (for science: **FL CPALMS/NGSSS**, **TX TEKS**, **VA SOL**, **NC 2023 SCOS**, **PA STEELS**, **OH Learning Standards**, plus **GA GSE** and **NY NYSSLS** due to distinct codes/Regents additions). Collect **every official standard code and concise official topic description** for the target subject and grade band.

## 3. Collect & Archive Authoritative Standards (`docs/standards/`)

**Start from the shared link registry** [`references/state-standards-links.md`](./references/state-standards-links.md) (Ron, 2026-12-11): every state's official standards pages by subject, kept for all the K–12 PlusBooks. Re-check the links you use and add new ones there.


Inside the target PlusBook repository (or during Phase 0 planning before repo creation), produce:

1. **`docs/standards/STATE-STANDARDS-SURVEY.md`:**
   - Complete **50-state + DC table** listing Jurisdiction, Tier (`Anchor` / `Framework-Adapted` / `Independent`), Official Standard Name, Year Adopted, Code Prefix/Pattern, and Official Agency URL.
   - Coverage summary showing what percentage of US states/students are covered at exact code level vs. framework crosswalk.
   - Key **state-unique topics** that go beyond the national anchor (e.g., in HS Earth Science: mineralogy & rock classification in VA/OH/FL, topographic/geologic mapping in VA/TX/NY, karst/groundwater in FL/VA, glacial geology in OH/NY, Sun–Earth–Moon cycles & weather station models in NY/FL/VA) so the PlusBook's learning path intentionally covers them!
2. **`docs/standards/sources/<JURISDICTION>.md`:**
   - One clean archival Markdown file per fully collected anchor/independent jurisdiction (`NGSS.md`, `FL.md`, `TX.md`, `VA.md`, `NY.md`, `NC.md`, `GA.md`, `PA.md`, `OH.md`, etc.) listing official standard codes, official titles/summaries, source URL, and verification date.
   - **Copyright hygiene:** Official US state education standards and NGSS performance expectation codes/identifiers are cited with official agency attribution; all lesson prose, examples, lab activities, and assessment items in the PlusBook remain 100% original work.
3. **`docs/standards/STANDARDS-CROSSWALK.md`:**
   - A canonical topic-cluster matrix aligning every planned PlusBook Part & Module against the national anchor AND every Tier 2/3 collected state's exact standard codes, explicitly flagging any state-specific or regional topics (e.g., regional state geology, local watershed laws) left to the classroom teacher (`teacher` / `course`).

## 4. Generate `standards-map.json` for the PlusBook Standards Tab (`W.18`)

Follow the machine-readable schema in [standards-map-schema.md](./references/standards-map-schema.md):

1. Write a deterministic script `tools/make_standards.py` (mirroring `tools/make_outcomes.py`) that holds the single source of truth mapping PlusBook module/item IDs ↔ state standard codes.
2. Generate both `docs/standards/STANDARDS-CROSSWALK.md` and `content/<book>/standards-map.json` from that script so documentation and the running app can never drift.
3. Validate that:
   - Every referenced `module` and `item` ID exists in `content/<book>/modules/`.
   - Every referenced `jurisdiction` code (`NGSS`, `FL`, `TX`, `VA`, `NY`, `NC`, `GA`, `PA`, `OH`, plus all Tier 1 & Tier 2 states mapped via `inherits`) is declared in `jurisdictions`.
   - Every standard in the national anchor and primary collected states is accounted for (either mapped to a module/item or explicitly marked `teacher` with a short note).

## 5. Verification Checklist

Before presenting the Phase 0 standards package to Ron:
- [ ] All **50 states + DC** appear in `STATE-STANDARDS-SURVEY.md` with verified adoption tier and official standard name.
- [ ] National anchor + all major independent/adapted states (`FL`, `TX`, `VA`, `NY`, `NC`, `GA`, `PA`, `OH`, `CA`, `MA`, etc.) have verified official standard codes.
- [ ] State-unique topics beyond the national anchor are highlighted in the proposed PlusBook Learning Path so teachers in non-NGSS states get full coverage.
- [ ] `standards-map.json` schema supports filtering by **State**, searching by **Standard Code or Keyword**, and viewing **This Item / This Module / Whole Book** alignments inside the **Standards** tab (`W.18`).
