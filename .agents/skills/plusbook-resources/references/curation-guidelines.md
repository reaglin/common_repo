# PlusBook Resource Curation & Verification Guidelines (`W.19`)

Use these rules whenever researching resources with the `plusbook-resources` skill so every PlusBook gets accurate, level-appropriate, durable, and copyright-clean external references.

## 1. Education-Level Fit Matrix

Always check `content/<book>/manifest.json` (`"educationLevel"`) and the book's `CLAUDE.md` before choosing links:

| Level | Prefix / Grades | Tone & Source Selection Rules |
|---|---|---|
| **`Elementary`** | `ES` (Grades 1–5) | Kid-safe, ad-light, visually engaging sites (NASA Space Place, National Geographic Kids, NOAA SciJinks, PBS Kids, PhET elementary sims, Crash Course Kids, SciShow Kids). Avoid dense graduate papers, paywalled journals, or unregulated forums. |
| **`MiddleSchool`** | `MS` (Grades 6–8) | Clear conceptual explanations with visuals and guided interactives (PhET, CK-12, USGS Education, NASA Climate Kids / Science, Bozeman Science intro, CrashCourse Kids / TED-Ed, Khan Academy middle school). Avoid calculus-heavy derivations. |
| **`HighSchool`** | `HS` (Grades 9–12) | Standard high-school / AP-ready depth (PhET, Desmos, GeoGebra, OpenStax High School / Intro College, NASA/NOAA/USGS, Khan Academy, CrashCourse, Bozeman Science, Organic Chemistry Tutor, Amoeba Sisters, MinutePhysics, 3Blue1Brown visual intuition). |
| **`College`** | No prefix (A.S., B.S., Grad) | Undergraduate/industry technical rigor (OpenStax, LibreTexts, MIT OCW, NIST, IEEE/ASME/OSHA/FASB/IRS overviews, official vendor datasheets & application notes, RealPars, EEVblog, Practical Engineering, 3Blue1Brown, StatQuest, Computerphile, official language/library docs). |

## 2. YouTube Channel Credibility Rules

Every `youtube` resource MUST come from an **established, reputable publisher active on YouTube for at least 2 years**:

### What Qualifies
- **Universities & Academic Institutions:** MIT OpenCourseWare, Stanford Online, Harvard CS50, Khan Academy, OpenStax, University department channels.
- **Government, Museums & Scientific Agencies:** NASA, NOAA, USGS, NIST, Smithsonian, American Museum of Natural History (AMNH), Royal Institution, Fermilab, CERN.
- **Established Educational Publishers & Vetted STEM/Domain Creators (2+ years active, proven technical accuracy):**
  - *Math & Statistics:* 3Blue1Brown, StatQuest with Josh Starmer, Numberphile, Professor Leonard, PatrickJMT, Eddie Woo, Khan Academy.
  - *Physics, Astronomy & Earth Science:* CrashCourse, PBS Space Time, MinutePhysics, Veritasium, Physics Girl, Bozeman Science, MinuteEarth, IRIS Earthquake Science, NASA Goddard / JPL, SciShow.
  - *Chemistry & Biology/Anatomy:* The Organic Chemistry Tutor, Professor Dave Explains, CrashCourse, Amoeba Sisters, Ninja Nerd, Armando Hasudungan, Periodic Videos, NileRed (concept demos only, note lab safety).
  - *CS, Programming, Databases, Web & AI:* CS50, Computerphile, 3Blue1Brown, Corey Schafer, Traversy Media, Web Dev Simplified, freeCodeCamp.org, Hussein Nasser, Two Minute Papers, Andrej Karpathy.
  - *Electrical, Circuits, PLCs, Instrumentation, Robotics & Manufacturing:* EEVblog, RealPars, Practical Engineering, The Engineering Mindset, GreatScott!, Ben Eater, All About Circuits, TITANS of CNC (educational basics), MIT OpenCourseWare, AutomationDirect (technical tutorials).
  - *Accounting & Business:* Accounting Stuff, Edspira, Farhat's Accounting Lectures, Khan Academy.
  - *Music Theory:* 12tone, Adam Neely, Rick Beato (theory lessons), MusicTheory.net / David Bennett Piano, Nahre Sol.
  - *K–12 (`ES`/`MS`):* Crash Course Kids, SciShow Kids, TED-Ed, National Geographic, PBS LearningMedia, Smithsonian Science Education Center.

### What to Exclude
- Channels less than 2 years old or with no identifiable institutional/educational track record.
- AI-generated voiceover/slop channels, clickbait thumbnails, sensationalist pseudo-science, or re-uploaded pirated clips.
- Unlisted/private/age-restricted videos or Shorts lacking substantive explanation.
- **Always live-verify via YouTube oEmbed** (`verify_resources.py --check-links`) to confirm the exact video URL, real title, and exact channel name. Never guess a video ID.

## 3. External Books & Copyright Hygiene

Per `CLAUDE.md` and `LearningCore/docs/PLUSBOOK-FEATURES.md` (`W.19`):
- **Metadata only — NEVER copy text, figures, or problem sets** from any copyrighted book.
- Required metadata: `title`, `authors[]`, `publisher`, `year`, `isbn13`, `cost` (`"paid"` or `"free"` for legitimate open editions), and an original 1–3 sentence `summary`.
- **Website link (`url`) is OPTIONAL:** Include `url` **only** when the book has its own official book website, official author page, or official publisher catalog page (e.g., `cambridge.org`, `mitpress.mit.edu`, `oreilly.com`, `pearson.com`, `openstax.org`, `nostarch.com`, author's `.edu` book page).
- **NEVER link to bookstores or affiliate retailers** (Amazon, Barnes & Noble, Chegg, AbeBooks, Bookshop, Goodreads, Walmart, eBay, etc.). Readers have the ISBN-13 to look up the book anywhere they choose.
- **Open Textbooks (`oer`):** Separate free online open textbooks (OpenStax, LibreTexts, MIT OCW, CK-12, Open Textbook Library) under the `oer` category with `cost: "free"` and their license (e.g., `CC BY 4.0`) so free-first learners find them immediately. (Still never copy CC BY-NC-SA prose into PlusBooks — link only!)

## 4. Equipment Research & Vendor Neutrality (`D4`)

1. **Source equipment directly from the module:**
   - First extract every item from `equipment:` frontmatter in the module's `content/<book>/labs/*.md` files.
   - Second scan every lesson `.md` file in the module for instruments, tools, sensors, test rigs, or safety gear discussed (e.g., multimeter, oscilloscope, PLC trainer, Rockwell/Siemens/AutomationDirect hardware, micrometer, Vernier caliper, streak plate, anemometer, burette, titration apparatus, stethoscope, oscilloscope probe).
   - Skip `equipment` if a module is purely conceptual/theoretical and mentions no physical apparatus (do not invent lab gear).
2. **Maintain vendor neutrality (`D4`):**
   - Provide a general educational overview link (`url`, e.g., Wikipedia, NIST, or manufacturer engineering guide explaining *how the instrument works*) whenever helpful.
   - In `vendors[]`, list **2–3 representative manufacturers or educational suppliers** when practical (e.g., `Fluke` + `Keysight` + `Digilent` for multimeters/oscilloscopes; `Pasco Scientific` + `Vernier` + `Ward's Science` for K–12/college science lab gear; `Mitutoyo` + `Starrett` for precision metrology; `Allen-Bradley / Rockwell Automation` + `Siemens` + `AutomationDirect` for PLCs).
   - Prefer stable manufacturer product-family or technical-guide URLs over volatile e-commerce SKU pages that 404 within months.

## 5. Additional 6 Categories — Best-Use Guidance

- **`simulation`:** Prioritize zero-login HTML5 interactive labs/visualizers that run in any modern browser (PhET, Desmos, GeoGebra, Falstad Circuit Simulator, Wokwi, Tinkercad Circuits, NASA Eyes, NOAA/USGS live map viewers, Stellarium Web).
- **`oer`:** Link directly to the specific matching chapter/unit on OpenStax, LibreTexts, MIT OCW, or CK-12 rather than only the site homepage when deep links are stable.
- **`standard`:** Link to official public summaries, open standards, safety sheets, or component datasheets (NIST Digital Library / WebBook, OSHA eTools, IEEE/ASME/ISO standard overview pages, TI/Microchip/Analog Devices datasheets & app notes, FASB/IRS publications). Do not link to paywalled PDF downloads without noting `cost: "paid"` or linking to the free public overview page.
- **`software`:** Link to official project homepages or documentation for free/open-source tools, compilers, libraries, CAD/EDA packages, and public datasets (Python.org, SQLite, KiCad, FreeCAD, Blender, NOAA NCEI, USGS Earthquake Catalog, NASA Earthdata, UCI ML Repository).
- **`audio`:** Link to durable official podcast/lecture pages (MIT OCW lecture audio/video, NPR Short Wave, Ologies, BBC In Our Time, PBS NOVA, university lecture archives) when an episode tightly illuminates the module.
- **`organization`:** Link to major professional societies, student chapters, certification bodies, and career profiles (IEEE, ASME, ACS, GSA, AICPA, SME, ISA, BLS Occupational Outlook Handbook) especially on foundational or capstone modules.

## 6. Link Hygiene & Verification Rules

- **Clean canonical URLs:** Strip tracking parameters (`utm_*`, `si`, `feature`, `fbclid`, `gclid`, `ref`). For YouTube videos, use `https://www.youtube.com/watch?v=<11-char-id>` (or canonical playlist URL `https://www.youtube.com/playlist?list=<id>`).
- **Prefer durable URLs:** Prefer official landing pages, Wikipedia stable article titles, `.gov`/`.edu` canonical paths, and DOIs/persistent archive links over blog posts or CDN-signed URLs.
- **Run `verify_resources.py --check-links --render-md`** on every completed research pass:
  - Hard HTTP errors (`404`, `410`, DNS failures, connection timeouts, dead YouTube oEmbeds) MUST be replaced before committing.
  - Bot-protection HTTP `403` / `429` responses from major publishers or `.gov` WAFs MUST be manually verified via web search or browser and documented with `"verificationNote": "Verified live in browser/search on YYYY-MM-DD (automated script receives HTTP 403 WAF response)."`
