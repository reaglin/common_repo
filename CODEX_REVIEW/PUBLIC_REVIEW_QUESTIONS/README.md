# PlusBook reviewer questions · December 18, 2026

These drafts cover 13 high school and 19 college books. The 307 open questions include 274 new prompts and the 33 existing EducationFoundations+ questions. Each file covers selected teaching decisions. The lesson identifiers point to the reviewed editions below.

## Handoff to Claude

1. Refresh the book and SoftwarePlus repositories. Compare each draft with the latest book `docs/review-questions.json` and website `site/<folder>/review-questions/questions.json`. Keep published numbers, edits and settled decisions. Merge distinct new prompts at unused numbers above the latest number. EducationFoundations+ questions 1–33 matched both sources at review time. Only 34–38 are additions there.
2. Read the lesson and confirm the choice marked `now` still describes it. The other choices invite feedback. Previously settled design choices can be evaluated through classroom experience without changing the book. The new numbers remain provisional until published.
3. Check the feedback program list in `site/feedback/programs.js`. These keys were missing at SoftwarePlus `f6683b8` — ‘robotics’, ‘hsgovernment’, ‘hschemistry’, ‘hshealth’, ‘hsenglish’, ‘hseconomics’, ‘hscomputerscience’, ‘hsfinearts’. Register or reconcile each key before publishing its questions. HSFineArts+ uses a proposed folder and an empty icon. Confirm the site path and supply the icon first. Its source was the local `codex/fine-arts` branch. EducationFoundations+ already has a review page despite lacking a book landing page.
4. After merging into each book, run the website generator from SoftwarePlus with the approved source files. For example, use `python -I -X utf8 tools/review-questions/build_review_questions.py ../EducationFoundationsPlus/docs/review-questions.json`. Check the generated pages, shared feedback index, and form preselection for book, question and lesson before deploying.

The importer at `f6683b8` generated all 32 pages in isolation. Checks covered the new lesson references, unique question numbers, generated anchors and feedback links. No forms were submitted. The review used source material and prior review notes. It did not include classroom trials or running each app.

## Question files

| Book | Open | Source repository | Revision |
| --- | ---: | --- | --- |
| [PLC+](plcplus.json) | 8 | PLCPlus | `e8fc014` |
| [Statistics+](statistle.json) | 7 | Statsitle | `a99fb4f` |
| [AppliedDatabase+](applieddatabase.json) | 8 | AppliedDatabasePlus | `21a8b8e` |
| [PythonProgramming+](python.json) | 7 | PythonPlus | `9b100e4` |
| [DataStructures+](datastructures.json) | 7 | DataStructuresPlus | `29f8654` |
| [WebDevelopment+](webdevelopment.json) | 8 | WebDevelopmentPlus | `8451251` |
| [CollegeAlgebra+](collegealgebra.json) | 8 | CollegeAlgebraPlus | `bf655cd` |
| [Accounting+](accounting.json) | 9 | AccountingPlus | `ea8e756` |
| [MusicTheory+](musictheory.json) | 8 | MusicTheoryPlus | `7346b78` |
| [HumanAnatomy+](anatomy.json) | 8 | HumanAnatomyPlus | `ac0cd1f` |
| [GeneralChemistry+](chemistry.json) | 9 | GeneralChemistryPlus | `af453b5` |
| [CollegeCalculus+](collegecalculus.json) | 7 | CollegeCalculusPlus | `27afa9c` |
| [Physics+](physics.json) | 9 | PhysicsPlus | `ad919cc` |
| [Circuits+](circuits.json) | 8 | CircuitsPlus | `2adfc7c` |
| [Instrumentation+](instrumentation.json) | 9 | InstrumentationPlus | `a779cbf` |
| [Robotics+](robotics.json) | 9 | RoboticsPlus | `aeb4c4d` |
| [ManufacturingFundamentals+](manufacturing.json) | 10 | ManufacturingFundamentalsPlus | `f028b76` |
| [ArtificialIntelligence+](ai.json) | 10 | ArtificialIntelligencePlus | `0b66eba` |
| [HSEarthScience+](hsearthscience.json) | 8 | HSEarthSciencePlus | `a00d415` |
| [HSPhysics+](hsphysics.json) | 8 | HSPhysicsPlus | `949e1d6` |
| [HSBiology+](hsbiology.json) | 9 | HSBiologyPlus | `52054f1` |
| [HSPersonalFinance+](hspersonalfinance.json) | 9 | HSPersonalFinancePlus | `bd0601d` |
| [HSMathematics+](hsmathematics.json) | 9 | HSMathematicsPlus | `a464b64` |
| [HSHistory+](hshistory.json) | 9 | HSHistoryPlus | `e0cae7d` |
| [HSGovernment+](hsgovernment.json) | 9 | HSGovernmentPlus | `130bda3` |
| [HSChemistry+](hschemistry.json) | 10 | HSChemistryPlus | `f077d04` |
| [HSHealth+](hshealth.json) | 8 | HSHealthPlus | `f3ff442` |
| [HSEnglish+](hsenglish.json) | 10 | HSEnglishPlus | `9206cd5` |
| [HSEconomics+](hseconomics.json) | 11 | HSEconomicsPlus | `9297cc0` |
| [HSComputerScience+](hscomputerscience.json) | 11 | HSComputerSciencePlus | `4391048` |
| [HSFineArts+](hsfinearts.json) | 9 | HSFineArtsPlus | `2b0c16f` |
| [EducationFoundations+](educationfoundations.json) | 38 | EducationFoundationsPlus | `7b4e34d` |

## Planning only

[Engineering Quality+](planning/EngineeringQualityPlus.md) and [Cybersecurity+](planning/CybersecurityPlus.md) each have four curriculum questions based on their course surveys. These eight prompts are separate from the count above. Hold them out of the website importer until lessons and feedback destinations exist.

## Sample questions by book

### Accounting+ · 3.3 · The journal

**Where should the first journal entry lead?**

- Current approach — Teach journal entries as one step in recording transactions.
- Alternative — Follow one sale through the journal, ledger and statements with the same amount highlighted.

Where would you pause to ask which balances change and which remain fixed?

### ArtificialIntelligence+ · 14.1 · Risk and the four functions

**When should a misplaced risk card reveal the answer?**

- Current approach — Name the correct risk-management function and explain it after a wrong placement.
- Alternative — Give a contrast between two candidate functions first and offer the full explanation on request.

What would you check on the next card to tell whether the feedback improved the learner’s reasoning?

### HumanAnatomy+ · 1.3 · Anatomical position and directional terms

**Whose left is it?**

- Current approach — Use anatomical position as the reference for direction words.
- Alternative — Alternate front and back views of one labeled figure, then remove the labels one at a time.

What would you ask a learner to point to after rotating the figure?

### AppliedDatabase+ · 4.3 · Second Normal Form (2NF)

**Where does partial dependency become clear?**

- Current approach — Teach second normal form between first and third normal form.
- Alternative — Use a single order-line table through all three stages and show an update anomaly at each split.

Which repeated fact would you have students find before naming the dependency?

### GeneralChemistry+ · 1.5 · Significant figures

**What should make a digit significant?**

- Current approach — Teach significant figures in the measurement unit.
- Alternative — Show readings of the same object from two scales with different graduations before giving counting rules.

Which pair of readings would help students explain why a trailing zero sometimes conveys information?

### Circuits+ · 7.2 · Reducing a network

**Where does a circuit reduction lose students?**

- Current approach — Separate reducing a network from working back to the individual components.
- Alternative — Keep the original schematic visible and highlight the components represented by each equivalent resistance.

At what reduction step should learners identify a pair of nodes before combining resistors?

### CollegeAlgebra+ · 5.5 · Variables on both sides

**What should moving a term mean?**

- Current approach — Practice equations with variables on both sides.
- Alternative — Show a balance and a line of algebra together, crossing out equal changes on each side.

Which step would you ask a student to explain when a negative coefficient remains?

### CollegeCalculus+ · 2.1 · The idea of a limit

**What should introduce a limit?**

- Current approach — Develop the idea of approaching a value before formal limit techniques.
- Alternative — Compare a graph with a hole, a table from both sides and a separately marked function value.

Which representation should students see last to test whether they distinguish the limit from the value?

### DataStructures+ · 5.6 · Queues vs. stacks, a comparison

**How should a stack and a queue be compared?**

- Current approach — Compare the two structures after students study each separately.
- Alternative — Feed the same arrivals into both from the outset and pause before each removal.

Which sequence of insertions and removals would expose a learner who is tracking only the newest item?

### EducationFoundations+ · 9.3 · What You Saw and What You Think It Meant

**Should an interpretation appear beside the observation?**

- Current approach — Separate what a teacher candidate observed from what the candidate thinks it meant in the Field Log.
- Alternative — Collect descriptions first, then have two readers propose different interpretations of one fictional entry.

Which phrase would you use to show where a description becomes an inference?

### HSBiology+ · 2.2 · Enzyme Specificity and Induced Fit

**How should an enzyme model move?**

- Current approach — Introduce enzyme specificity through induced fit.
- Alternative — Contrast a rigid fit with a model that changes shape during binding, then ask which features each misses.

What should learners explain about the two models before applying one to a new substrate?

### HSChemistry+ · 1.1 · Pure Substances, Mixtures & Conservation of Mass

**Where does the measured mass go?**

- Current approach — Use conservation of mass alongside the classification of matter.
- Alternative — Show the same reaction in open and closed diagrams with a movable boundary around what is weighed.

What should learners include in their explanation if the reading on one balance falls?

### HSComputerScience+ · 1.1 · Positional Binary & Decimal Conversion

**What should a binary digit do on screen?**

- Current approach — Connect binary and decimal representations through place value.
- Alternative — Let students flip one bit and predict the change in the decimal total before recalculation.

Which change would reveal a learner who treats every bit as worth one?

### HSEarthScience+ · 1.1 · The Electromagnetic Spectrum and Color

**How should invisible light be represented?**

- Current approach — Introduce the electromagnetic spectrum as a range of radiation.
- Alternative — Show one object at several wavelengths with a key explaining how display colors were assigned.

What should students say about a color in the image to show they understand what the instrument measured?

### HSEconomics+ · 1.2 · Law of Increasing Opportunity Cost vs. Constant Cost

**What should the frontier reveal first?**

- Current approach — Connect increasing opportunity cost with a production frontier.
- Alternative — Move one worker at a time between tasks and build the table before drawing the curve.

Which pair of successive moves would help learners explain why the cost changes?

### HSEnglish+ · 1.2 · Subject–Verb Agreement Across Intervening Phrases

**When should agreement clues disappear?**

- Current approach — Teach subject–verb agreement across intervening phrases.
- Alternative — Show the sentence with the intervening phrase temporarily dimmed, then restore it for an independent edit.

Which intervening noun would best reveal whether learners are matching the verb to the nearest word?

### HSFineArts+ · 1.2 · Choose where the eye goes

**Where does the eye go first?**

- Current approach — Change the size of the sun in the harbor scene and compare first impressions.
- Alternative — Collect three anonymous first-glance reports before revealing what the artist hoped viewers would notice.

How would you handle different answers without treating one viewer’s preference as the correct one?

### HSGovernment+ · 3.3 · Dual vs. Cooperative Federalism, Grants & Laboratories of Democracy

**How should a shared responsibility be traced?**

- Current approach — Compare dual and cooperative federalism.
- Alternative — Follow one fictional public project through funding, rulemaking and administration at several levels.

Which decision should students assign to an institution before labeling the model?

### HSHealth+ · 2.1 · Eustress, Acute Stress & the HPA Axis

**When should the biological vocabulary appear?**

- Current approach — Introduce different types of stress alongside the body’s stress response.
- Alternative — Begin with two fictional school situations and map the response sequence before adding its technical names.

Which part of the sequence would benefit most from a labeled diagram?

### HSHistory+ · 0.1 · Primary vs. Secondary Sources and the HIPP Protocol

**Can one source serve two different purposes?**

- Current approach — Begin by distinguishing primary and secondary sources.
- Alternative — Present one later textbook passage as evidence about both an earlier event and the era when the textbook was written.

How would you ask students to justify the classification for each research question?

### HSMathematics+ · 2.4 · Lab: Linear Battery Drain and Function Modeling

**What should a battery model do after zero?**

- Current approach — Use a steadily draining laptop battery to model a linear function.
- Alternative — Extend the line beyond the meaningful interval, then ask learners to restrict the model and defend both endpoints.

When would you introduce the distinction between the domain of the formula and the domain of the situation?

### HSPersonalFinance+ · 2.3 · Progressive Tax Brackets and Marginal vs. Effective Rates

**How should a tax example survive a change of year?**

- Current approach — Use a dated bracket example and a stacked-bucket picture of progressive rates.
- Alternative — Begin with an explicitly fictional two-bracket schedule, then apply the same reasoning to the dated example.

Which version would you teach first so students can separate the method from numbers that change?

### HSPhysics+ · 1.1 · Position, Displacement & Motion Graphs

**How should a motion graph begin?**

- Current approach — Connect position and displacement with graphs of motion.
- Alternative — Ask students to sketch a walk away, a pause and a return before showing a synchronized graph.

What segment would reveal whether a student reads the graph as a picture of the path?

### Instrumentation+ · 6.4 · Type A and Type B uncertainty

**How should uncertainty sources be sorted?**

- Current approach — Introduce Type A and Type B evaluations in the statistics unit.
- Alternative — Pair a series of repeat readings with supplied calibration information and ask how each contribution was estimated.

Which example would stop learners equating evaluation method with the physical cause of an error?

### ManufacturingFundamentals+ · 3.1 · Hazard recognition

**How should a learner inspect a scene?**

- Current approach — Introduce hazard recognition in a dedicated lesson.
- Alternative — Show one illustrated work area twice, first for an independent inspection and then with an annotated explanation.

Which detail do novices often overlook that would make a useful second look?

### MusicTheory+ · 2.3 · Simple and compound meter

**How should learners feel the difference between meters?**

- Current approach — Compare simple and compound meter in the rhythm unit.
- Alternative — Play six equal subdivisions with two different accent patterns before revealing the written meters.

Would you ask students to tap the beat or mark the groups first? What would you listen for?

### Physics+ · 2.3 · Components with trigonometry

**Where should the angle be measured from?**

- Current approach — Resolve vectors into components using trigonometry.
- Alternative — Show the same vector with an angle measured first from one axis and then from the other.

Which prediction would reveal whether students reason about the adjacent side or always assign cosine to the horizontal?

### PLC+ · 4.4 · The scan cycle

**When should the next scan be revealed?**

- Current approach — Explain the repeating input, program and output cycle.
- Alternative — Pause a ladder trace before each output update and ask for a prediction.

If a pushbutton changes halfway through a simulated scan, what would help students explain which value the program sees?

### PythonProgramming+ · 1.4 · Variables and Assignment

**How should assignment be traced?**

- Current approach — Introduce a variable as a name for a value.
- Alternative — Add a line-by-line table showing the name, current value and unit in a conversion program.

Which intermediate value should a learner predict before running the code?

### Robotics+ · 3.5 · Repeatability, accuracy and resolution

**How should precision of motion be judged?**

- Current approach — Compare repeatability, accuracy and resolution together.
- Alternative — Plot successive arrivals, their center and the commanded target in stages.

Which example would distinguish a tight cluster in the wrong place from a scattered cluster centered on target?

### Statistics+ · 2.2 · Measures of central tendency

**Which data set should introduce averages?**

- Current approach — Teach measures of center before the separate lesson on variability.
- Alternative — Begin with two samples that have the same mean and different spreads.

What would make students question whether a single average adequately describes a process?

### WebDevelopment+ · 3.3 · The box model

**How should the box model be introduced?**

- Current approach — Study the box model before CSS layout techniques.
- Alternative — Resize a box with visible content, padding and border measurements under two sizing rules.

What width should students calculate before they see the browser result?
