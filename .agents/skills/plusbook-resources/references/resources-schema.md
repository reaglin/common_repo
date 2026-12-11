# `resources.json` Schema (`W.19` — PlusBook Resources Tab)

Every PlusBook resource-research pass writes `<TargetRepo>/docs/resources.json` (single source of truth) and deterministically renders `<TargetRepo>/docs/RESOURCES.md` via `scripts/verify_resources.py --render-md`.

When the PlusBook is updated to adopt **W.19 (Resources tab)** in `LearningCore`, `docs/resources.json` is promoted into `content/<book>/resources.json` (or compiled via a book tool) so `Learning.Core.Content.ResourceCatalog` and the WPF **Resources** tab can:
1. Show external resources aligned to **This Item**, **This Module**, or the **Whole Book**;
2. Filter by **Category** (Website, YouTube Video, Book, Equipment, Simulation, Open Textbook/OER, Standard/Datasheet, Software/Dataset, Audio/Documentary, Professional Society);
3. Filter by **Free only** (`cost == "free"`) and search by keyword, publisher, author, channel, or equipment name;
4. Open verified external links safely in the user's browser (with the book's privacy page noting that Resources open external websites).

## Top-Level JSON Structure

```json
{
  "schemaVersion": "1.0",
  "madeBy": "plusbook-resources skill (rendered to docs/RESOURCES.md by verify_resources.py)",
  "bookId": "hsearthscience",
  "bookTitle": "HSEarthScience+ — High School Earth and Space Science",
  "educationLevel": "HighSchool",
  "lastVerified": "2026-12-11",
  "notes": "Curated external resources for W.19 Resources tab integration. All links live-verified on lastVerified.",
  "resources": [
    {
      "id": "book-openstax-astronomy-2e",
      "category": "oer",
      "scope": "book",
      "modules": [],
      "items": [],
      "title": "OpenStax Astronomy 2e",
      "publisher": "OpenStax (Rice University)",
      "url": "https://openstax.org/details/books/astronomy-2e",
      "license": "CC BY 4.0",
      "cost": "free",
      "summary": "Peer-reviewed open textbook covering light, spectra, stellar evolution, the solar system, and cosmology at an accessible introductory level. Useful as a free supplemental reference throughout Part I.",
      "verifiedDate": "2026-12-11"
    },
    {
      "id": "m1-nasa-em-spectrum",
      "category": "website",
      "scope": "module",
      "modules": ["he.m1"],
      "items": ["he.m1.01"],
      "title": "Introduction to the Electromagnetic Spectrum",
      "publisher": "NASA Science",
      "url": "https://science.nasa.gov/ems/01_intro/",
      "cost": "free",
      "summary": "Clear illustrated NASA overview of radio waves through gamma rays, wavelength and frequency relationships, and how space telescopes observe non-visible bands.",
      "verifiedDate": "2026-12-11"
    },
    {
      "id": "m1-yt-crashcourse-light",
      "category": "youtube",
      "scope": "module",
      "modules": ["he.m1"],
      "items": ["he.m1.01", "he.m1.02"],
      "title": "Light: Crash Course Astronomy #24",
      "channel": "CrashCourse",
      "channelEstablished": "2006",
      "duration": "10:33",
      "url": "https://www.youtube.com/watch?v=jjy-eqWM38g",
      "cost": "free",
      "summary": "Astronomer Phil Plait explains how wavelength, color, atomic emission/absorption spectra, and the Doppler shift reveal a star's composition and motion.",
      "verifiedDate": "2026-12-11"
    },
    {
      "id": "m1-phet-blackbody",
      "category": "simulation",
      "scope": "module",
      "modules": ["he.m1"],
      "items": ["he.m1.01"],
      "title": "Blackbody Spectrum Interactive Simulation",
      "publisher": "PhET Interactive Simulations (University of Colorado Boulder)",
      "url": "https://phet.colorado.edu/en/simulations/blackbody-spectrum",
      "cost": "free",
      "format": "Interactive HTML5 Simulation",
      "summary": "Lets students adjust temperature from a light bulb to a hot blue star and watch the peak wavelength and visible color shift across the electromagnetic spectrum.",
      "verifiedDate": "2026-12-11"
    },
    {
      "id": "m9-book-manual-mineralogy",
      "category": "book",
      "scope": "module",
      "modules": ["he.m9"],
      "items": ["he.m9.01", "he.m9.02"],
      "title": "Earth Materials: Introduction to Mineralogy and Petrology",
      "authors": ["Cornelis Klein", "Anthony Philpotts"],
      "publisher": "Cambridge University Press",
      "year": 2016,
      "edition": "2nd Edition",
      "isbn13": "978-1-316-60885-2",
      "url": "https://www.cambridge.org/highereducation/books/earth-materials/648C785E70C205A6E595F727F90F1750",
      "cost": "paid",
      "summary": "Standard illustrated reference covering crystal symmetry, Mohs hardness, cleavage, streak, and igneous/sedimentary/metamorphic rock formation for students and teachers wanting deeper background.",
      "verifiedDate": "2026-12-11"
    },
    {
      "id": "m9-equip-mohs-streak-kit",
      "category": "equipment",
      "scope": "module",
      "modules": ["he.m9"],
      "items": ["he.m9.02"],
      "title": "Mohs Hardness & Mineral Streak Test Kit",
      "equipmentType": "Classroom Lab Kit",
      "usedIn": "Lab: Hands-On & Virtual Mineral Identification Practical (lab-mineral-id.md)",
      "url": "https://en.wikipedia.org/wiki/Mohs_scale",
      "vendors": [
        {
          "name": "Ward's Science",
          "role": "edu-supplier",
          "url": "https://www.wardsci.com/"
        },
        {
          "name": "Carolina Biological Supply",
          "role": "edu-supplier",
          "url": "https://www.carolina.com/"
        }
      ],
      "cost": "paid",
      "summary": "Physical test kit containing unglazed porcelain streak plates, glass scratch plates (hardness 5.5), copper strips (3.5), steel nails, and reference mineral specimens for hands-on mineral identification.",
      "verifiedDate": "2026-12-11"
    }
  ]
}
```

## Field Specification

### Top-Level Fields
| Field | Type | Required | Description |
|---|---|---|---|
| `schemaVersion` | string | Yes | Currently `"1.0"`. |
| `madeBy` | string | Yes | Generator attribution. |
| `bookId` | string | Yes | Matches `manifest.json` `"id"` (e.g., `"hsearthscience"`). |
| `bookTitle` | string | Yes | Display title of the PlusBook. |
| `educationLevel` | string | Yes | One of `"Elementary"`, `"MiddleSchool"`, `"HighSchool"`, `"College"`. |
| `lastVerified` | string | Yes | ISO date `YYYY-MM-DD` of the most recent verification pass. |
| `notes` | string | No | Optional notes on scope (e.g., which Parts/modules were researched so far). |
| `resources` | array | Yes | Ordered array of resource objects. |

### Common Fields (Every Resource Object)
| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Unique lowercase slug (`^[a-z0-9][a-z0-9_-]*$`), e.g. `m1-nasa-em-spectrum` or `book-nist-constants`. |
| `category` | string | Yes | One of the 10 enum values below. |
| `scope` | string | Yes | `"book"` (Whole-Book Essential) or `"module"` (attached to one or more modules). |
| `modules` | string[] | Yes | Exact module IDs from `content/<book>/modules/*/module.md` (e.g. `["he.m1"]`). Must be `[]` when `scope == "book"`, and non-empty when `scope == "module"`. |
| `items` | string[] | No | Optional array of exact item IDs (e.g. `["he.m1.01"]`) for item-level filtering in `W.19`. Every listed item ID must exist in `content/<book>/modules/`. |
| `title` | string | Yes | Clear title of the resource (exact video/book/page title). |
| `summary` | string | Yes | Original 1–3 sentence description (min 30 chars) explaining what the resource is and how it supports the module. |
| `cost` | string | Yes | `"free"`, `"freemium"`, or `"paid"`. |
| `verifiedDate` | string | Yes | ISO date `YYYY-MM-DD` when the URL/citation was last verified. |
| `verificationNote` | string | No | Optional note (e.g., if a government/publisher WAF returns HTTP 403 to automated scripts despite loading cleanly in a browser). |
| `levelNotes` | string | No | Optional note on level fit (e.g., `"Great visual intro for grades 9–12"` or `"Advanced stretch reference"`). |

### Category Enum & Category-Specific Fields

| `category` | Display Label | Required Extra Fields | Optional Extra Fields |
|---|---|---|---|
| `website` | Websites | `publisher`, `url` | `license` |
| `youtube` | YouTube Videos | `channel`, `channelEstablished`, `url` | `duration` |
| `book` | External Books | `authors` (string[]), `publisher`, `year` (int), `isbn13` | `edition`, `url` (**official book/publisher/author site ONLY; omit if none**) |
| `equipment` | Equipment | `equipmentType` + at least one of `url` or non-empty `vendors[]` | `usedIn`, `url` (general overview/spec page), `vendors` (`[{name, role, url}]`) |
| `simulation` | Interactive Simulations & Online Tools | `publisher`, `url` | `format`, `license` |
| `oer` | Open Textbooks & OER | `publisher`, `url` | `authors`, `license`, `format` |
| `standard` | Standards, Datasheets & Official Manuals | `publisher`, `url` | `standardCode`, `format` |
| `software` | Free Software, Libraries & Public Datasets | `publisher`, `url` | `license`, `format` |
| `audio` | Podcasts, Audio Lectures & Documentaries | `publisher`, `url` | `duration`, `format` |
| `organization` | Professional Societies & Career Guides | `publisher`, `url` | `format` |

### `vendors[]` Entry (for `equipment`)
- `name` (string, required): Manufacturer or educational supplier name (e.g., `"Fluke"`, `"Keysight"`, `"Pasco Scientific"`, `"Vernier"`, `"Ward's Science"`).
- `role` (string, required): One of `"manufacturer"`, `"edu-supplier"`, `"distributor"`, `"open-hardware"`.
- `url` (string, required): Official vendor/manufacturer product-family, category, or technical info URL (prefer stable category/product-family pages over short-lived individual SKU URLs).

## Validation Guarantees (`verify_resources.py`)
- Every `id` is unique and slug-formatted.
- Every `modules[]` and `items[]` ID matches a real module or item in the target PlusBook's `content/<book>/modules/`.
- Every `book` has a valid 13-digit ISBN-13 checksum and NEVER links to a blocked bookstore/retailer domain (`amazon.*`, `barnesandnoble.com`, `chegg.com`, `ebay.*`, `walmart.com`, `target.com`, `bookshop.org`, `abebooks.com`, `thriftbooks.com`, `goodreads.com`).
- Every `youtube` URL is a valid YouTube video or playlist URL, verified live via YouTube's oEmbed API (`--check-links`), with channel active 2+ years (`channelEstablished`).
- Every HTTP/HTTPS URL strips tracking parameters (`utm_*`, `si`, `feature`, `fbclid`, `gclid`).
- Every `module` in scope is checked against the recommended 4–10 resources density target (reported as a warning, not a hard failure, if a module naturally has slightly fewer or more).
