# `standards-map.json` Schema (Learning Core `W.18` — K–12 Standards Tab)

Every K–12 PlusBook (`ES`, `MS`, or `HS` prefix) ships `content/<book>/standards-map.json`, generated deterministically by `tools/make_standards.py` alongside `docs/standards/STANDARDS-CROSSWALK.md`.

`Learning.Core.Content.StandardsMap` loads this file and powers the **Standards** tab (`StandardsPanel` in `Learning.Wpf`) so teachers, parents, and students can:
1. View every standard aligned to the **current item** or **current module**;
2. Filter by **State / Jurisdiction** (all 50 states + DC + National anchor such as NGSS);
3. Search across the **entire book** by standard code (e.g., `SC.912.E.6.3`, `HS-ESS2-1`, `ES.7`, `112.49`) or keyword (e.g., `plate tectonics`, `radiometric`) and click straight to the aligned module/item;
4. See explicit notes for state-unique or regional standards left to the classroom teacher (`teacher`).

## JSON Structure

```json
{
  "madeBy": "tools/make_standards.py (docs/standards/STANDARDS-CROSSWALK.md)",
  "educationLevel": "HighSchool",
  "gradeBand": "9-12",
  "subject": "Earth and Space Science",
  "nationalAnchor": "NGSS",
  "jurisdictions": [
    {
      "code": "NGSS",
      "name": "Next Generation Science Standards (National)",
      "framework": "NGSS High School Earth and Space Sciences",
      "tier": "anchor",
      "year": 2013,
      "url": "https://www.nextgenscience.org/"
    },
    {
      "code": "CA",
      "name": "California",
      "framework": "California Next Generation Science Standards (CA NGSS)",
      "tier": "direct-adoption",
      "inherits": "NGSS",
      "year": 2013,
      "url": "https://www.cde.ca.gov/pd/ca/sc/ngssstandards.asp",
      "note": "Direct NGSS adoption with California Environmental Principles & Concepts (EP&Cs)."
    },
    {
      "code": "FL",
      "name": "Florida",
      "framework": "Florida NGSSS / CPALMS Earth/Space Science (2001310)",
      "tier": "independent",
      "year": 2008,
      "url": "https://www.cpalms.org/"
    }
  ],
  "standards": [
    {
      "jurisdiction": "NGSS",
      "code": "HS-ESS2-1",
      "domain": "Earth's Systems",
      "summary": "Model how internal and surface processes operate at different spatial and temporal scales to form continental and ocean-floor features.",
      "modules": ["he.m5", "he.m6"],
      "items": ["he.m5.01", "he.m5.03", "he.m6.02"]
    },
    {
      "jurisdiction": "FL",
      "code": "SC.912.E.6.4",
      "domain": "Earth Structures",
      "summary": "Analyze how specific geologic processes and features are expressed in Florida and elsewhere (karst, limestone, coastlines).",
      "modules": ["he.m6", "he.m7"],
      "items": ["he.m6.04", "he.m7.02"],
      "note": "Includes general karst & coastal geology; local Florida county field examples are left to the classroom teacher."
    }
  ]
}
```

## Field Rules & Inheritance

- **`educationLevel`**: One of `"Elementary"`, `"MiddleSchool"`, `"HighSchool"`, `"College"`.
- **`jurisdictions`**:
  - Must include the `nationalAnchor` (e.g., `NGSS`) plus every US state (`AL`–`WY` + `DC`) so **any** US teacher selecting their state gets immediate, accurate results!
  - **`inherits`**: When a state directly adopts the national anchor (Tier 1) or maps onto its performance expectations (Tier 2 without separate codes), setting `"inherits": "NGSS"` makes the **Standards** tab automatically display all inherited `NGSS` standards plus any state-specific additions (e.g., NY inherits `NGSS` and adds `HS-ESS1-7` and `HS-ESS2-8`).
  - Independent-code states (`FL`, `TX`, `VA`, `NC`, `GA`, `PA`, `OH`, etc.) list their own exact official standard codes directly in `standards[]`.
- **`standards[]`**:
  - `modules`: Array of module IDs in `content/<book>/modules/`. Empty only when `coverage` is `"teacher"` (explicitly left to the classroom teacher, e.g., state-specific physiographic provinces or local environmental regulations).
  - `items`: Optional finer-grained item IDs within those modules so the **Standards** tab on an item highlights exact item matches first, followed by module-level matches.
  - `coverage`: Optional `"full"` (default), `"partial"`, or `"teacher"`.
- **Validation (`ContentValidator`):**
  - Verifies every `jurisdiction` on a standard exists in `jurisdictions`.
  - Verifies every `inherits` target exists in `jurisdictions`.
  - Verifies every `module` and `item` ID exists in the loaded `ContentPackage`.
  - Verifies no duplicate `(jurisdiction, code)` entries exist.
