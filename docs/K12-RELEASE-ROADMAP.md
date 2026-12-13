# K–12 PlusBooks — Standards-Driven Release Roadmap

**Created:** 2026-12-12  
**Updated:** 2026-12-12 *(Ron: consolidated HS Algebra 1, Geometry, Algebra 2, Pre-Calculus 1 & Pre-Calculus 2 into a single `HSMathematics+` book; promoted free `HSPersonalFinance+` to immediate next build after `HSBiology+`)*  
**Scope:** Elementary (`ES`, Grades 1–5), Middle School (`MS`, Grades 6–8), and High School (`HS`, Grades 9–12) PlusBooks  
**Architecture Baseline:** `HSEarthScience+` v3.0.0 (`LearningCore 3.3.6`, `W.18` 50-state + DC Standards tab, `W.19` Resources tab, Phase 8 pedagogy: one topic per item, labeled Learn figure, drawn interactive Example, 200-seed graded Exercise with named mistakes, 4-question practice quiz, 12-question Module Check, inexpensive classroom + app-only Lab per module)

---

## 1. How US K–12 Standards Are Organized (The Structural Driver)

Every K–12 PlusBook must mirror **how states organize courses and administer assessments**, not just how college textbooks divide disciplines. Across all 50 states + DC, five structural realities dictate the cleanest PlusBook catalog and release sequence:

### A. Federal Assessment Gates (ESSA) & State End-of-Course (EOC) Exams
Under the federal **Every Student Succeeds Act (ESSA)**, every state must test:
- **Mathematics & ELA:** Annually in **Grades 3–8** and once in **High School** (most states use **Algebra 1** and/or **Geometry** EOCs).
- **Science:** Once in **Grades 3–5** (almost always **Grade 5**), once in **Grades 6–8** (almost always **Grade 8**), and once in **High School** (overwhelmingly **Biology** EOC, or an integrated HS science test heavily weighted to Biology).
- **High School Graduation Mandates Beyond STEM:** **30 states** now mandate a standalone **Personal Finance** course (>75% of US public HS students); **10+ states** now mandate a **Computer Science** credit (with 30+ requiring every HS to offer it); **U.S. History** and **Government/Civics** are near-universal graduation requirements.

### B. How Each Subject's Standards Partition by Grade Band

| Subject Area | National Anchor | Major Independent State Frameworks | Elementary (`ES`, 1–5) | Middle School (`MS`, 6–8) | High School (`HS`, 9–12) |
|---|---|---|---|---|---|
| **Science** | **NGSS** (20 states + DC direct; 25 states NRC-adapted = 46/51) | **FL** NGSSS/CPALMS *(B.E.S.T. vote Dec 2026)*, **TX** TEKS (Ch. 112), **VA** SOL, **NC** 2023 SCOS, **OH** OLS | **Grade-by-grade** (each grade blends Physical + Life + Earth/Space + Engineering) | **Grade band (6–8)** — states split ~50/50 between **Discipline** (Earth/Life/Physical) and **Integrated** (6/7/8) | **Course-based Big 4:** Biology (`HS-LS`), Chemistry (`HS-PS1`), Physics (`HS-PS2–4`), Earth & Space (`HS-ESS`) + Physical Science / Env. Science |
| **Mathematics** | **CCSS-M** (~41 states + DC) | **FL** B.E.S.T. Math, **TX** TEKS (Ch. 111), **VA** 2023 SOL, **IN**, **OK**, **NE**, **SC**, **AK** | **Grade-by-grade** (OA, NBT, NF, MD, G) | **Grade-by-grade** (Grade 6, Grade 7, Grade 8 / Pre-Algebra: RP, NS, EE, F, G, SP) | **6 Conceptual Categories** (`N, A, F, G, S, M`) organized into **Traditional** (*Algebra 1 → Geometry → Algebra 2*, ~85% of schools) or **Integrated** (*Math I–III*) |
| **Computer Science** | **CSTA K–12 CS Standards** (Levels `1A`, `1B`, `2`, `3A`, `3B`) | State CS adaptations (FL, TX, VA, CA, NY, NC, IN, SC, GA) | **Banded:** `1A` (K–2), `1B` (3–5) | **Banded:** `2` (6–8) | **Banded:** `3A` (9–10, all students) + `3B` (11–12, specialty / AP CSP / AP CSA) |
| **Engineering & Tech** | **NGSS ETS1** + **ITEEA STEL** (2020) | State CTE / STEM pathways (PA STEELS `3.5`, MA STE) | Integrated into Science | Integrated / STEM elective | Standalone Engineering Design / Tech Ed electives |
| **Personal Finance & Economics** | **CEE / Jump$tart** National Standards for Personal Financial Education | State mandates (30 states standalone Personal Finance; ~30 states Economics) | Embedded in Math/SS | Embedded / elective | **Standalone semester courses:** Personal Finance, Economics |
| **Social Studies & Civics** | **NCSS C3 Framework** (Civics, Economics, Geography, History) | **Every state sets its own** History/Civics/State History standards (high state divergence) | Grade-by-grade (community → state → early US) | Grade-by-grade (World Geography, Ancient/World, US to 1877) | **Course-based:** U.S. History, World History, American Government / Civics |
| **ELA / Literacy** | **CCSS-ELA** | FL B.E.S.T. ELA, TX TEKS ELAR, VA SOL | Grade-by-grade (phonics, reading, writing) | Grade-by-grade (6, 7, 8) | Banded (`9–10`, `11–12`) — less simulation-driven than STEM/Finance |

---

## 2. Key Architectural Decisions Driven by the Standards

1. **High School Science = 1 Book per Core Course (4 Core + 3 Optional Electives):**
   Matches how every US high school schedules, assigns teachers, and tests science. All 50 states' official HS science links are **already harvested and verified** in `.agents/skills/k12-state-standards/references/state-standards-links.md`, giving Waves 1 & 1b an enormous head start.
2. **High School Math = One Unified 5-Part Book (`HSMathematics+`) with Integrated Standards Cross-Tagging:**
   Consolidate **Algebra 1, Geometry, Algebra 2, Pre-Calculus 1, and Pre-Calculus 2** into a single unified PlusBook (**`HSMathematics+`**, code `hm`, 5 foldable Parts) rather than fragmenting across four separate apps. One download carries a high school student across all 4 years of core math (from 9th-grade Algebra 1 EOC through Pre-Calculus), reuses one shared graphing/geometry/symbolic engine, and cross-tags Integrated **Math I / II / III** standards inside `standards-map.json` (`W.18`) so Integrated-pathway schools map directly to the exact modules they need. (`HSStatistics+` stays separate as an independent AP/4th-year data & statistics track.)
3. **Middle School Science = 3 Discipline Books (`MSLifeScience+`, `MSPhysicalScience+`, `MSEarthScience+`):**
   Because NGSS defines 6–8 as a band and states split 50/50 between discipline-specific and integrated sequences, **3 discipline books serve both models**: discipline schools adopt one book per grade, while integrated schools pull modules across the trio by standard code via the `W.18` Standards tab. Together they cover the federal **ESSA Grade 8 science exam** nationwide.
4. **Elementary (`ES`) = Two-Band Multi-Part Books (`Grades 1–2` and `Grades 3–5`):**
   Elementary standards are grade-by-grade, but shipping 10 tiny single-grade apps fragments Store discovery and maintenance. Instead, structure **Upper Elementary (`Grades 3–5`)** as one PlusBook per subject (`ESScience3-5+`, `ESMath3-5+`) with **3 foldable Parts = Grade 3, Grade 4, Grade 5** — directly targeting the federal **ESSA Grades 3–5 Math & Grade 5 Science tests** in a single download. Follow with **Early Elementary (`Grades 1–2`)** once reading-level UX (audio read-aloud default, larger touch-friendly controls) is tuned for younger learners.
5. **Prioritize High-Interactivity Subjects First:**
   PlusBooks' superpower is **offline interactive visualizers, virtual labs, deterministic 200-seed problem generators, and named-misconception feedback**. Science, Math, Computer Science, Engineering, Personal Finance, and Economics benefit *far* more from this model than prose-heavy ELA or highly state-divergent local History courses.

---

## 3. Prioritized Release Roadmap (Waves 1–6)

### Wave 1 — High School Core Science "Big 4" *(Immediate Priority)*
*Reuses the 50-state science standards link registry built for `HSEarthScience+` AND your existing college STEM calculation engines.*

| Order | PlusBook (Repo) | Book Code | Standards Anchor | Engine / Portfolio Reuse | Strategic Rationale |
|---|---|---|---|---|---|
| **1.0** | **HSEarthScience+** (`HSEarthSciencePlus`) | `he` | `NGSS HS-ESS1–3` + 50 states | *Shipped v3.0.0* | Template & gold standard (`LearningCore 3.3.6`, Phase 8). |
| **1.1** | **HSBiology+** (`HSBiologyPlus`) | `hb` | `NGSS HS-LS1–4` + 50 states | *Built v3.0.0 (Claude Round 2 / QA)* | **#1 required HS science course & EOC exam in the US.** Highest K–12 adoption impact. |
| **1.2** | **HSPersonalFinance+** (`HSPersonalFinancePlus`) *(FREE)* | `hf` | CEE / Jump$tart National Standards + 50 states (~30 state mandates) | *Next Up (Free flagship)*; financial math aligned with `AccountingPlus` | **~30 states mandate a standalone HS Personal Finance course** (>75% of US students). Free full-book flagship showcases interactive paycheck/tax, budget, credit, loan, investing, and insurance labs. |
| **1.3** | **HSChemistry+** (`HSChemistryPlus`) | `hc` | `NGSS HS-PS1` + 50 states | **High reuse** from `GeneralChemistryPlus` (periodic table, molar mass, stoichiometry, gas laws, pH/equilibrium) | Fast build; #2 most-taken HS lab science; massive interactive lab advantage (virtual titration, molecular geometry, reaction balancing). |
| **1.4** | **HSPhysics+** (`HSPhysicsPlus`) | `hp` | `NGSS HS-PS2–4` + 50 states | **High reuse** from `PhysicsPlus` (kinematics, Newton's laws, energy, waves, optics, circuits) | Completes the HS Big 4; algebra-based (grade 9–11 math) with drawn motion/force/wave/circuit visualizers. |

### Wave 2 — Unified High School Mathematics (`HSMathematics+`) *(Highest Classroom & Parent Demand)*
*Builds the 50-state CCSS-M + FL B.E.S.T. / TX TEKS / VA SOL math link registry once, and delivers all five core HS math courses in one unified 5-Part PlusBook (then reuses the registry across MS/ES math books).*

| Order | PlusBook (Repo) | Book Code | Standards Anchor | Engine / Portfolio Reuse | Strategic Rationale |
|---|---|---|---|---|---|
| **2.1** | **HSMathematics+** (`HSMathematicsPlus`) | `hm` | CCSS-M `N/A/F/G/S` + `+` standards (5 Parts: **Algebra 1 · Geometry · Algebra 2 · Pre-Calculus 1 · Pre-Calculus 2** + Integrated Math I–III cross-tags) | **High reuse** from `CollegeAlgebraPlus` & `CollegeCalculusPlus` + new interactive 2D Euclidean/coordinate geometry & proof bench | **One unified app covering all 4 years of HS math** (Algebra 1 EOC, Geometry EOC, Algebra 2, and full two-semester Pre-Calculus) — zero fragmentation for students, parents, and schools, with one shared graphing/CAS/geometry engine. |

### Wave 3 — High-Mandate Modern HS Graduation & Bridge Science Courses
*Targets fast-growing state graduation mandates and high-enrollment 9th–12th STEM courses.*

| Order | PlusBook (Repo) | Book Code | Standards Anchor | Engine / Portfolio Reuse | Strategic Rationale |
|---|---|---|---|---|---|
| **3.1** | **HSComputerScience+** (`HSComputerSciencePlus`) | `hk` | **CSTA Level 3A** (core 9–10) + **3B** (11–12 / AP CSP aligned) | **High reuse** from `PythonPlus`, `WebDevelopmentPlus`, `DataStructuresPlus`, `AppliedDatabasePlus`, `ArtificialIntelligencePlus` | Mandatory for HS graduation in 10+ states and offered in 30+. Interactive binary/logic gates, algorithm stepper, Python sandbox, networking/packet lab, data/AI literacy. |
| **3.2** | **HSPhysicalScience+** (`HSPhysicalSciencePlus`) | `hs` | `NGSS HS-PS1–4` (intro 9th-grade scope) + TX IPC `§112.44`, FL, GA, AL, NC, OH | **Very high reuse** from `HSChemistry+` & `HSPhysics+` | Required 9th-grade bridge course in many states for students not taking separate Chem + Physics. |
| **3.3** | **HSEnvironmentalScience+** (`HSEnvironmentalSciencePlus`) | `hv` | `NGSS HS-LS2` + `HS-ESS3` + FL `#2001340`, TX `§112.50`, VA 2025 SOL, GA | **Very high reuse** from `HSEarthScience+` & `HSBiology+` | Rapidly growing HS graduation science elective and AP Environmental Science prep. |

### Wave 4 — Middle School Core Science & Math (Grades 6–8)
*Covers federal **ESSA Grade 8 Science** and **Grades 6–8 Annual Math** assessments across all 50 states.*

| Order | PlusBook (Repo) | Book Code | Standards Anchor | Engine / Portfolio Reuse | Strategic Rationale |
|---|---|---|---|---|---|
| **4.1** | **MSLifeScience+** (`MSLifeSciencePlus`) | `ml` | `NGSS MS-LS1–4` + 50 states | Down-leveled visual/lab patterns from `HSBiology+` | Core Grade 7 (discipline) / 6–8 (integrated) life science. |
| **4.2** | **MSPhysicalScience+** (`MSPhysicalSciencePlus`) | `mp` | `NGSS MS-PS1–4` + 50 states | Down-leveled from `HSChemistry+` & `HSPhysics+` | Core Grade 8 (discipline) / 6–8 (integrated) matter, forces, energy, waves. |
| **4.3** | **MSEarthScience+** (`MSEarthSciencePlus`) | `ms` | `NGSS MS-ESS1–3` + 50 states | Down-leveled from `HSEarthScience+` | Core Grade 6 (discipline) / 6–8 (integrated) Earth & space science. |
| **4.4** | **MSPreAlgebra+** (`MSPreAlgebraPlus`, Grade 8) | `m8` | CCSS-M Grade 8 (`8.NS, EE, F, G, SP`) + 50 states | Down-leveled from `HSMathematics+` (Part I) | Critical bridge into HS Algebra 1; highest tutoring/parent demand in middle school math. |
| **4.5** | **MSMath6+** & **MSMath7+** (`MSMath6Plus`, `MSMath7Plus`) | `m6`, `m7` | CCSS-M Grades 6 & 7 + 50 states | Shared MS math visualizer kit (ratios, number line, fractions, probability) | Completes full 6–8 ESSA math coverage. |
| **4.6** | **MSComputerScience+** (`MSComputerSciencePlus`) | `mk` | **CSTA Level 2** (Grades 6–8) | Simplified from `HSComputerScience+` | Strong middle-school STEM / digital citizenship elective. |

### Wave 5 — High School Upper-Level STEM, Economics & Civics
*Completes the college-prep STEM ladder and core C3 social studies requirements.*

| Order | PlusBook (Repo) | Book Code | Standards Anchor | Engine / Portfolio Reuse | Strategic Rationale |
|---|---|---|---|---|---|
| **5.1** | **HSStatistics+** (`HSStatisticsPlus`) | `ht` | CCSS-M `S` + GAISE II + AP Stats intro | Reuses `Statistics+` (`Statistle`) | Fastest-growing 4th-year HS math alternative to Pre-Calculus (Pre-Calculus 1 & 2 live in `HSMathematics+`). |
| **5.2** | **HSEconomics+** (`HSEconomicsPlus`) | `ho` | NCSS C3 Economics + CEE Voluntary Standards | Interactive supply/demand, elasticity, GDP/inflation, monetary/fiscal policy labs | Required in ~30 states; pairs naturally with `HSPersonalFinance+`. |
| **5.3** | **HSGovernment+** (`HSGovernmentPlus`) | `hi` | NCSS C3 Civics + State Civics Exam mandates | Interactive constitutional cases, branch checks/balances, electoral/legislative sims, Citizenship Civics Test practice | Near-universal graduation requirement + mandatory civics test in most states. |
| **5.4** | **HSEngineeringDesign+** (`HSEngineeringDesignPlus`) | `hr` | `NGSS HS-ETS1` + **ITEEA STEL** | Reuses `CircuitsPlus`, `ManufacturingFundamentalsPlus`, `RoboticsPlus` | Direct pipeline into Ron's flagship college engineering-technology PlusBooks! |
| **5.5** | **HSAnatomy+** (`HSAnatomyPlus`) | `hn` | State HS Anatomy & Physiology electives (FL, TX, AL, OH, WV) | Down-leveled from `HumanAnatomyPlus` | Popular 11th/12th-grade health-science / CTE elective. |

### Wave 6 — Elementary School (`ES`, Grades 1–5) & Broader Humanities
*Requires age-appropriate `LearningCore` UX tuning (simpler navigation, default Windows Read Aloud narration, larger touch/click targets, shorter 150–300 word lessons).*

| Order | PlusBook (Repo) | Book Code | Structure & Standards Anchor | Strategic Rationale |
|---|---|---|---|---|
| **6.1** | **ESScience3-5+** (`ESScienceUpperPlus`) | `es` | **3 Parts = Grade 3, Grade 4, Grade 5** (`NGSS 3–5` + 50 states) | Directly prepares students for the federally mandated **ESSA Grade 5 Science exam** in one app. |
| **6.2** | **ESMath3-5+** (`ESMathUpperPlus`) | `em` | **3 Parts = Grade 3, Grade 4, Grade 5** (`CCSS-M 3–5` + FL/TX/VA) | Directly supports federal **ESSA Grades 3–5 annual math tests** (multiplication, fractions, area, decimals). |
| **6.3** | **ESEarlyScience+** & **ESEarlyMath+** (`Grades 1–2`) | `e1`, `e2` | **2 Parts = Grade 1, Grade 2** (`NGSS 1–2`, `CCSS-M 1–2`) | Audio-first, highly visual early-reader editions after `LearningCore` ES-UX polish. |
| **6.4** | **HSUSHistory+** & **HSWorldHistory+** | `hu`, `hw` | NCSS C3 History + state US History EOCs | High adoption, lower interactive-simulation density than STEM/Finance; best tackled with dedicated primary-source & interactive-map/timeline templates. |

---

## 4. Shared Infrastructure & Standards Registries to Build Once, Reuse Everywhere

To keep build velocity high across Waves 1–6 without repeating research:

1. **Shared Standards Link Registries** (in `.agents/skills/k12-state-standards/references/`):
   - `state-standards-links.md` *(already populated for all 50 states + DC for Science — extend with Biology/Chemistry/Physics/MS/ES direct links as each book runs)*
   - `state-math-standards-links.md` *(create once at the start of Wave 2 for CCSS-M + independent states; reused by all 8 HS/MS/ES math books)*
   - `state-cs-finance-standards-links.md` *(create once at the start of Wave 3 for CSTA + Personal Finance + C3 Economics/Civics)*
2. **Learning Core Shared Capabilities Needed Across the Roadmap:**
   - **Now (`3.3.6`, merge `phase-i-k12-shell` to `master`):** Already supports `W.18` Standards tab, 70/30 Exercise+Quiz split, theme-safe workspaces, and 3-level Part→Module→Topic trees.
   - **Before Wave 2 (`HSMathematics+`):** `W.19` Resources tab in `LearningCore` + native math/equation typesetting (so fractions, exponents, and radicals render cleanly without backtick workarounds).
   - **Before Wave 6 (`ES` Grades 1–5):** Elementary reading mode in `LearningCore` (one-click Read Aloud prominence, larger buttons/fonts, simplified Start screen).
3. **Reserved Book Code Map (Zero Collisions with `LearningCore/docs/OUTCOME-MAP.md`):**
   - Existing College + HS: `mf, plc, c, ro, in, ph, ca, cc, gc, st, py, ds, db, wd, ha, ac, mt, eq, fm, me, ia, mc, ai, he, hb`
   - Reserved K–12:
     - **HS Science:** `he` (Earth), `hb` (Biology), `hc` (Chemistry), `hp` (Physics), `hs` (Physical Science), `hv` (Environmental), `hn` (HS Anatomy)
     - **HS Math:** `hm` (`HSMathematics+` — Algebra 1, Geometry, Algebra 2, Pre-Calculus 1 & 2), `ht` (HS Statistics)
     - **HS Modern/C3/STEM:** `hf` (Personal Finance), `hk` (HS CS), `ho` (Economics), `hi` (Government/Civics), `hr` (HS Engineering), `hu` (US History), `hw` (World History)
     - **MS:** `ml` (Life), `mp` (Physical), `ms` (Earth & Space), `m6` (Math 6), `m7` (Math 7), `m8` (Pre-Algebra/Math 8), `mk` (MS CS)
     - **ES:** `es` (Science 3–5), `em` (Math 3–5), `e1` (Science 1–2), `e2` (Math 1–2)

---

## 5. Summary Recommendation: Next 6 Builds

Updated build order after `HSEarthScience+` (shipped) and `HSBiology+` (built, entering Claude Round 2 & QA):

1. **`HSPersonalFinance+`** *(Wave 1.2 — **NEXT UP, FREE in full**; ~30-state graduation mandate; huge interactive advantage; high Store visibility)*
2. **`HSChemistry+`** *(Wave 1.3 — fast build reusing `GeneralChemistryPlus` engine)*
3. **`HSPhysics+`** *(Wave 1.4 — fast build reusing `PhysicsPlus` engine; completes HS Science Big 4!)*
4. **`HSMathematics+`** *(Wave 2.1 — unified 5-Part HS Math book: Algebra 1, Geometry, Algebra 2, Pre-Calculus 1, Pre-Calculus 2; reuses `CollegeAlgebraPlus` & `CollegeCalculusPlus`)*
5. **`HSComputerScience+`** *(Wave 3.1 — CSTA 3A/3B; reuses `PythonPlus`, `WebDevelopmentPlus`, `DataStructuresPlus`, `AppliedDatabasePlus`, `ArtificialIntelligencePlus`)*
6. **`HSEconomics+`** *(Wave 5.2 — pairs naturally with `HSPersonalFinance+` for states with joint Economics & Personal Finance requirements)*
