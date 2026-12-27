# Finishing the programs that are not published

Read from Partner Center on 2026-12-27 (Ron: "develop a plan to complete the ones that are not published"). 59 products are listed.
36 are live. This is the other 23.

## The rule that decides the order: how often we submit

HSPhysics+ (2026-12-15) and HSEconomics+ (2026-12-23) were both rejected under policy **1000.2.4**, "repeated excessive
submissions". The HSEconomics+ report, read 2026-12-27, names nothing wrong in the book, and none was recorded for HSPhysics+. The second came the day after several new books were submitted together.
The report says Microsoft may remove apps from the Store when an account is not in good standing.

**Proposed pace: one new product at a time.** Submit the next one only when the one before it is out of certification, and not on a
day with updates or add-ons. This is our reading of two rejections; Microsoft gives no number.

## A. Submitted: nothing to do but wait

| Product | State |
|---|---|
| EducationFoundations+ | In certification (2026-12-27) |
| MarkdownViewer+ | In certification (2026-12-27) |
| HSChemistry+, HSEnglish+ | In certification (both 2026-12-22); past Microsoft's "up to 3 business days", so look again after the holidays |

Partner Center shows these four as "Waiting to be released" in the list. On the pages opened (EducationFoundations+, HSChemistry+) that is certification; there is no button to press.
**HSGovernment+ and Tinnitus+ are live now** (our records said in certification, and not submitted): their go-live steps are due, and HSGovernment+'s Part II add-on.

## B. Finished books: submit in this order

| # | Product | What is left | Who |
|---|---|---|---|
| 1 | **HSEconomics+** | The same package can go again: allowed since 2026-12-24. Send it when group A is clear | Ron says go; Claude submits |
| 2 | **HSComputerScience+** | Ron's review of the hand-test copy of 2026-12-23; then latest Learning Core, package, WACK, website listing | Ron, then Claude |
| 3 | **Cybersecurity+** | Written (121 modules). Round 20 (about 90 minutes), Patrick's fact lists, then the Store kit; Parts III, V, VI locked | Ron, Patrick, then Claude |
| 4 | **HSHealth+** | Hand test; a health teacher's look at the emergency guidance, or Ron's word to release without it; rebuild the package | Ron, then Claude |
| 5 | **HSPhysics+** | After the Physics+ name change (section C). Move from Learning Core 3.5.4 to the latest, new package in place of the 3.0.0 in the draft | Claude, then Ron tests |
| 6 | **HSFineArts+** | Hand test; create the studio-pass add-on; write the release sheet, screenshots and listing | Ron, Claude |

## C. Physics+ becomes UniversityPhysics+

Physics+ is live with users. UniversityPhysics+ is reserved as a **separate** product (nothing in it).

- **Recommended: rename the live product.** Release the name from the empty UniversityPhysics+ product, reserve it on Physics+, and
  send the change as an update. Users keep their book and progress and get updates; it is not one more new product. Risk: between
  the two steps the name is free for someone else to take, so do both in one sitting.
- **Otherwise:** publish UniversityPhysics+ as a new book. Current users stay on Physics+ and must install again, and there are two physics books in the Store.

The update already prepared (3.6.0) carries the new name in the title, icon, splash, About and website. The folder, code name and item IDs do not change.

## D. Programs still to build

| Product | Where it stands | Next |
|---|---|---|
| **CourseConverter+** | Makes websites; converting between LMSs is next | Ron's exports; handoff in `docs/handoffs/` |
| **Retirement+** | Phase 1 of the plan; Ron's hand test waits since 2026-09-05 | Test, then phase 2 (the projection) |
| **Shopping+** | Name only: no notes in this folder | Ron: what is it? |

## E. Books still to write

| Order | Product | Why there | Start with |
|---|---|---|---|
| 1 | **EngineeringCore+** | Taught in every engineering program; follows the math, chemistry and physics books | Section F |
| 2 | **EngineeringQuality+** | Survey done; guides were requested 2026-12-02 | Collect the guides, plan |
| 3 | **FluidMechanics+** | Hydraulics and pneumatics (ETM2315C: 13 colleges, guide ready) | After EngineeringCore+ settles who owns fluids theory |
| 4 | **Mechatronics+**, then **IndustrialAutomation+**, **Microcontrollers+** | They build on PLC+, Robotics+ and Circuits+ | Guides requested 2026-12-02 |
| 5 | **HSPsychology+**, **HSHumanGeography+** | Two new high school books | State standards survey |
| — | **QualityAssurance+** | The old name of EngineeringQuality+ | Ron: give the name up? |

Reserved names lapse if the product is not submitted within **three months** (Partner Center, "Manage app names"). Reservation dates are not on the
pages read; check them for this group before choosing the order.

## F. EngineeringCore+: proposal

The courses most engineering majors share, plus **Engineering Paths**: what each discipline does, what it requires, licensing (FE, PE).
Survey of floridacourserepo.com, 2026-12-27 (colleges offering it in brackets):

| Subject | Guides ready | Requested 2026-12-27 | Next to request |
|---|---|---|---|
| Engineering Paths, introduction | EGS1006C (3), EGN1007C (4), EGN1002C (2) | EGS1006 (7), EGN1002 (5) | EGS2035 ethics (2) |
| Statics | EGN2312 (9), EGN3311 (7) | | |
| Dynamics | EGN2322 (7), EGN3321 (7) | | |
| Materials | EGN3365 (6), CGN3501C (4) | | EMA3010 (2) |
| Strength of materials | EML3011 (3), EGN2332C (2), EGN3331C (2) | EGN3331 (6) | |
| Thermodynamics | **none** | EGN3343 (6), EML3100 (5) | EML3101 (4) |
| Fluids | EML3015 (3), CWR3201C (2), EGN3353C (1) | | CWR3201 (7) |
| Electrical, electronics | EEL3111 (6), EEL3003 (3), EEE3308 (3), EGN3373 (2) | | EGS2373 (2) |

The site takes five requests an hour and writes guides overnight.

**Six Parts:** I Engineering Paths and Foundations · II Statics · III Dynamics · IV Materials and Strength of Materials ·
V Thermodynamics and Fluids · VI Electrical and Electronics.

**Boundaries:** Circuits+ keeps circuit analysis; Part VI reviews it and teaches electronics. FluidMechanics+ keeps hydraulic and pneumatic systems;
Part V teaches the theory. Statistics+ keeps engineering statistics.

**Reuse:** units and symbolic answers, free-body diagrams from Physics+, the circuit engine. **New:** beams and trusses,
stress-strain and Mohr's circle, steam and gas property tables.

**First step:** Phase 0 (`.agents/skills/plusbook-development/SKILL.md`), once the thermodynamics guides are published.

## The duplicate HSEconomics+

There is one. The list, a search and "Manage app names" each show a single product, 9MTLHQSXG7VT, with one name. The list loads
as you scroll, so the second row was probably a display fault in the page. **Do not delete anything**: that one product holds the finished submission.

## Questions for Ron

1. Physics+: rename the live product (recommended), or publish a new one?
2. EngineeringCore+: are the six Parts right, and which are free? (Suggested: I and II free, III–VI $14.99 add-ons.)
3. What is Shopping+? May the name QualityAssurance+ be given up?
4. HSHealth+: wait for a health teacher, or release?
5. Is one new product at a time the right pace?
