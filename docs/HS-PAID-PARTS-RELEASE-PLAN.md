# Release plan — the six High School PlusBooks with paid Parts

Written 2026-12-15. Ron, the same day: "I am planning on releasing them today. We simply want to make sure we have a release plan
for all of the books that have paid parts … I do want the user to see what topics are available in paid parts, they simply can't
access them until they pay for the part." His choice: **locked from day one** (the add-ons are created today and their Store IDs
built in; the paid Parts show every module and lesson title, locked, with Unlock).

| Book | Repo | Free | Paid add-ons ($14.99 each, durable) | Store ID | Packaging |
|---|---|---|---|---|---|
| HSPhysics+ | `HSPhysicsPlus` | Start here, Part I (M1–10, 20) | Part II · Semester 2 (M21–30, 40) | none yet | to build |
| HSChemistry+ | `HSChemistryPlus` | Start here, Part I (M1–10, 20) | Part II · Semester 2 (M21–30, 40) | none yet | to build |
| HSBiology+ | `HSBiologyPlus` | Start here, Part I (M1–12, 20) | Part II · Semester 2 (M21–30, 40) | none yet (name reserved 2026-12-12) | scripts exist |
| HSGovernment+ | `HSGovernmentPlus` | Start here, Part I (M1–8, 10) | Part II · Citizenship, Elections, Policy & Comparative Government (M21–30) | none yet | to build |
| HSHistory+ | `HSHistoryPlus` | Start here, Part I · World History | Part II · European History; Part III · American History | none yet | to build |
| HSMathematics+ | `HSMathematicsPlus` | Start here, Part I · Algebra 1 | Part II · Geometry; Part III · Algebra 2 & Pre-Calculus; Part IV · Probability & Statistics | none yet (name reserved 2026-12-13) | to build |

Ten add-ons in all. The two free books (HSEarthScience+ 3.0.0 in certification, HSPersonalFinance+) are not part of this plan.

## What the learner sees (Learning Core 3.4.4, `PAID-PARTS.md` P.3)

- **Locked Part** (real add-on ID, not owned): the Part heading with a lock, every module title and every lesson title in the path
  (as Part I shows them folded); nothing opens; the Part page and a click on a locked item offer **Unlock Part II — $14.99** (the
  Store's own window, the price in the learner's currency) and **I have a promotional code…**.
- **After purchase:** the Part opens at once, no restart; a refund locks it again; progress is kept either way.
- **The gap, accepted by Ron:** Partner Center accepts an add-on only after its app is published. From the day an app goes live until
  its add-on is certified (submitted the same day, usually 1–3 days), Unlock shows the Store's error message. The testers' notes say
  so (risk: certification may question a purchase button that fails; the notes explain the add-on is submitted after publication).
- Tools stay free; held-back wording ("in development") disappears once a real ID is in the manifest.

## Stages

Each stage lists who acts. **Ron** = only Ron can (identity, tax, WACK as administrator, uploads over 10 MB, the IARC terms box, the
final Submit). **Claude** = code, documents, art, and the Partner Center forms filled in with Claude in Chrome for Ron to confirm.

### 1. Partner Center: products and add-ons (Ron + Claude in Chrome) — first, today

| # | Step | Who | Done when |
|---|---|---|---|
| 1.1 | Reserve the names not yet reserved (`HSPhysics+`, `HSChemistry+`, `HSGovernment+`, `HSHistory+`; check `HSBiology+`, `HSMathematics+`) | Ron (Claude can fill the form) | each app has a Store ID (12 characters) |
| 1.2 | Read each app's **Product identity** (Package/Identity/Name, Publisher `CN=E88392BA-A722-4B3A-8372-04403A55AA63`, Package Family Name) | Claude | recorded in the book's `docs/release/STORE-SUBMISSION.md` §9 |
| 1.3 | **Create the ten add-ons** (durable; product IDs `part2-semester2`, `part2-european-history`, `part3-american-history`, `part2-geometry`, `part3-algebra2-precalc`, `part4-probability-statistics`, …); fill in pricing ($14.99 USD), listing (≤ 200 characters: "The second semester of …, Modules N to M, as shown in the software, will be unlocked."), 300 × 300 icon, privacy answers; **do not submit** | Claude fills, Ron confirms | each add-on's Store ID recorded (§9a) |

### 2. The books: IDs and wording (Claude; one agent per book, in parallel)

| # | Step | Done when |
|---|---|---|
| 2.1 | Store ID into `StoreUpdates.StoreId` (About shows the Store link; Check for a new version works) | tests |
| 2.2 | Add-on Store IDs into `manifest.json` `parts ▸ addOn` (through the generator where content is generated) and the book's `PartTwoStore`/`PartsStore`/`PaidParts` constants | strict gate; the packaging script refuses `ADDON-ID-PENDING` |
| 2.3 | Wording: Start here, Part pages, About, Help, manifest note, README say "Part II is a $14.99 Microsoft Store add-on; all its lessons are listed; unlock to open them", not "in development" | grep finds no "in development" for paid Parts |
| 2.4 | Tests: `PaidPartTests` expect a **locked** Part (titles listed, nothing opens, Unlock offered), the developer switch still opens it, no held-back placeholder left | all tests green |
| 2.5 | Version `3.0.0` in `Directory.Build.props`, AppxManifest and content manifest; hand-test copy rebuilt | Ron's quick look: a locked Part shows its lesson titles |

### 3. Packaging and store art (Claude; in the same agents)

| # | Step | Done when |
|---|---|---|
| 3.1 | `packaging\` as HSBiology+'s (`AppxManifest.xml`, `pack.ps1`, `make-msixupload.ps1`, `run-wack.ps1`, `make-store-assets.ps1` drawing tiles from the book's icon) for the five books without it | `make-msixupload.ps1 -IdentityName … -Publisher … -VerifyFamilyName` builds `artifacts\store\*.msixupload` |
| 3.2 | `store\images`: StoreLogo 300 × 300, box art, hero 1920 × 1080 (the splash art), **screenshots 1280 × 720** (off-screen renders: Start, a lesson, an Example, an Exercise, a Tool, the Standards tab, a locked Part) | 6–10 screenshots each |
| 3.3 | `docs/release/STORE-SUBMISSION.md` (model: HSEarthScience+): listing, features, short description, search terms, captions, testers' notes (the add-on gap, `PLUSBOOK_OWNED_PARTS` is not in the Store build), privacy URL, age rating answers (digital purchases: yes; random items: no), build command | complete |
| 3.4 | Built bundle read back (version, `addOn` IDs in the packaged manifest) | checked |

### 4. softwareplus.ai (Claude; Ron sees before deploy)

| # | Step | Done when |
|---|---|---|
| 4.1 | A page per book (`hsphysics/`, `hschemistry/`, `hsbiology/`, `hsgovernment/`, `hshistory/`, `hsmathematics/`): what it teaches, free Part, paid Parts and price, institutional purchases, Standards tab, screenshots, Store link once live | pages written |
| 4.2 | A privacy page per book: AI (optional, the learner's own key), "Feedback you send", Resources open outside sites, **"purchases are made and kept by the Microsoft Store; the program only asks the Store which parts you own"** | the URL in each submission works |
| 4.3 | Deploy: `deploy.ps1 -Status`, then `-Only hsphysics,hschemistry,…` | live before the submissions |

### 5. Submit the apps (Ron)

**Pacing (Ron, 2026-12-15): at most one Store submission per day** (app, update or add-on). HSPhysics+ 3.0.0 was rejected on
2026-12-15 under policy 1000.2.4, "repeated excessive submissions" (no fault in the book; new apps allowed again from 2026-12-17).
If another such message comes, widen the spacing. No deadline: the HS books are wanted by well into January 2027; quality first.
Drafts (pricing, properties, IARC, listing) are prepared ahead; only Submit is paced.

| Date (about) | Submission | Status |
|---|---|---|
| 2026-12-15 | HSEarthScience+ 3.0.1 (update) | live 2026-12-15 |
| 2026-12-15 | HSBiology+ 3.0.0 | in certification |
| 2026-12-15 | HSPhysics+ 3.0.0 | rejected (1000.2.4) |
| 2026-12-17 | HSPhysics+ 3.0.0, the same draft resubmitted | |
| ~2026-12-19 | HSPersonalFinance+ 3.0.0 (free, no add-ons) | package built; draft: pricing, properties, IARC answers |
| ~2026-12-22 | HSMathematics+ 3.0.0 | package built; draft: pricing, properties, IARC answers; 3 add-ons created |
| ~2026-12-26 | HSHistory+ 3.0.0 | package built; draft: pricing, properties, IARC answers; 2 add-ons created |
| as each app goes live | its add-ons, one per day | |

Codex Astra is reworking the interactive elements of every item (Ron, 2026-12-15; Neon's first builds were below standard). A book
whose interactivity changes gets a new package before its submission day.

| # | Step | Who |
|---|---|---|
| 5.1 | WACK on each package (`packaging\run-wack.ps1`, administrator) | Ron |
| 5.2 | Upload each `.msixupload` (browser tool cannot upload over 10 MB) | Ron |
| 5.3 | Pricing Free, properties, age rating (IARC terms box), listing, screenshots, testers' notes | Claude fills; Ron ticks the IARC box |
| 5.4 | **Submit** each app | Ron |
| 5.5 | `RELEASES.md` rows (3.0.0, In certification) | Claude |

### 6. After each app is live (Claude + Ron)

| # | Step | Who |
|---|---|---|
| 6.1 | Submit that app's add-on(s) (already filled in, 1.3) | Ron's word, Claude submits |
| 6.2 | When the add-on is live: a real purchase on the Store copy and a refund (or a promotional code) unlocks and relocks the Part | Ron |
| 6.3 | Go-live: site page says "on the Microsoft Store" with the link, home tile, `apps.json`, tag `v3.0.0`, `RELEASES.md` Live | Claude |
| 6.4 | Promotional codes for reviewers and teachers (Partner Center) | Ron |

## Order for today

1. **Now, in parallel:** Ron + Claude in Chrome do stage 1 (names, identities, ten add-ons) · Claude's agents do 2.3, 2.4, 3.1–3.3 and
   stage 4 with the IDs left as one constant per book to fill in.
2. **As each book's IDs arrive:** 2.1, 2.2, 2.5, 3.4 → package → stage 5 for that book. Books go one at a time as they are ready;
   HSBiology+ first (its packaging exists and its name is reserved).
3. **Days after:** stage 6 per book as each app goes live.
