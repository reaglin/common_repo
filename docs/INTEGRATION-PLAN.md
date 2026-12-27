# One set of tools: how the programs work together

**The plan for connecting every program** (Ron, 2026-12-27: *"improve and integrate all the programs and to provide features that are
truly useful"*). It sits above each program's own `docs/DEVELOPMENT-PLAN.md` and above `CourseProject\docs\DEVELOPMENT-PLAN.md`, which
already connects CourseBuilder+, Accessibility+ and Alignment+ and is the model for the rest. Facts here were read from the code on
2026-12-27, not from descriptions.

*(no icon)* = to do · ⚠️ = needs action or an answer from Ron · ✅ = verified by Ron.

## The test for every connection

It must save a teacher a step they do by hand today, or help a student learn. If we cannot name the step, we do not build it.

## What each program is for

| Stage | Programs |
|---|---|
| **Make** | CourseBuilder+ (courses), Gamify+ (games), Author+ (books), VideoStories+ (video), TrafficLab+ (simulations) |
| **Improve** | Accessibility+, Alignment+ |
| **Move and publish** | **CourseConverter+** (between learning systems and formats, and to the web) |
| **Teach and learn** | The PlusBooks |
| **Measure** | Assessment+ |

Each keeps its one job and hands the rest over; none grows a copy of another's main feature (the course family's rule, 2026-11-22).

## What works today

- CourseBuilder+ → Accessibility+ and Alignment+ → back again, through a shared course project folder.
- Gamify+ → CourseBuilder+: a built game is imported into a module and goes out with the website and the course export.
- Any LMS course export → website, in CourseConverter+.
- Course export → Assessment+ (read only).

## What is missing or broken

| # | Gap | Why it matters | Where the work is |
|---|---|---|---|
| G1 | Ron's games made with Claude live on claude.ai, one link each; Gamify+ imports one file at a time | 22 games in 6 classes. **Collected 2026-12-27** into `GamifyPlus\library\`; the features are still to build | Handoff 1 |
| G2 | **A PlusBook cannot accept a Gamify+ result.** The book expects seven parts signed with a class code (`ReportSigning.cs`); Gamify+ writes six signed with a game key (`CompletionCode.cs`) | The link was built on the book side and cannot work with a real game | Handoff 3 |
| G3 | **A PlusBook's exported game deck cannot be opened in Gamify+.** Nothing in Gamify+ reads `gamify-plus-deck/1` | Every book module could become a review game in one step | Handoff 3 |
| G4 | A game's score never reaches an LMS gradebook | Teachers copy scores by hand | Handoff 3 |
| G5 | Nothing but CourseBuilder+ writes a course cartridge, and it writes only version 1.3 | CourseConverter+ cannot convert to another LMS yet | Handoff 2 |
| G6 | A PlusBook's quizzes cannot go to CourseBuilder+ or an LMS | A teacher using the book retypes them | After Handoff 2 |
| G7 | Assessment+ does not read the shared course project or its outcomes | Outcomes are entered again | Phase 4 |
| G8 | TrafficLab+ pages and Claude-made pages are not recognised as activities by CourseBuilder+ | Imported by hand, as "Web game" | Phase 4 |
| G9 | Copies that drift: the cartridge reader 6 times, the quiz reader 4, the GitHub Pages publisher 6, the accessibility checker 4 | A fix in one is missing in the others | Handoff 2 starts it; one at a time after |

## The phases

**The order is by usefulness, and each phase ends with something Ron can try.**

| Phase | What | Ends with |
|---|---|---|
| 1 | **The game library** (Handoff 1): Ron's games in Gamify+, organized by class, published as a catalog | A public page like the Classroom Game Shelf, with the games themselves on it |
| 2 | **Move a course** (Handoff 2): one shared library that reads and writes course packages; CourseConverter+ converts one LMS's export for another | A Brightspace course opened in Canvas or Moodle |
| 3 | **Games that count** (Handoff 3): one result line that every program accepts; a book's module becomes a game; scores to the LMS | A game played inside a PlusBook, its result accepted |
| 4 | **The wider family**: Assessment+ joins the course project (outcomes in, results back); CourseBuilder+ recognises simulations and Claude-made pages; book quizzes out as course quizzes | A course's outcomes entered once and used in four programs |
| 5 | **One of each shared part**: publisher, accessibility checker, moved into shared libraries as each program is next released | No copies |

## Making games with Claude easier

The survey of 18 of Ron's pages (2026-12-27) found most scored games share one shell: **name → about ten rounds → progress strip →
immediate explanation → cheat sheet → report**. What differs is the engine in the middle. So:

1. **A starter kit** in Gamify+ (Handoff 1, part D): the instructions to give Claude, so a new game arrives ready: no web fonts, no
   internet, playable by clicking alone, its questions kept in one list, its score reported to Gamify+.
2. **The staged case** as a Gamify+ game type (case → graded steps → hints → explanation). It covers Fit to Predict, Distribution
   Detective, Burden of Proof, Fit for Purpose and Spec to Silicon. Needs Gamify+ plan 9.3 (records inside an item).
3. **Then into the books**, once Phase 3 works: Dependence and Fit to Predict → Statistics+; JOIN in the Fun → AppliedDatabase+; Build
   to Spec → DataStructures+; Four-DOF Arm Trainer → Robotics+. Each passes the book's subject review first.

## Open questions for Ron

1. ⚠️ **May a game belong to more than one class?** *Recommended: one class for now; a copy covers the rare case.*
2. ⚠️ **Which games are public?** Four are private on Claude now (named in `GamifyPlus\library\README.md`). A published
   catalog makes everything in it public. *Recommended: leave those four out until you say so; one is a graded assignment.*
   **Ron, 2026-12-27: he will review the four and say. They stay out until then.**
3. ⚠️ **What should a game's result do in a PlusBook: practice, or count in the score?** *Recommended: practice, since the score counts
   only module checks (your decision for EducationFoundations+, 2026-12-22).*
4. ⚠️ **Which conversion first?** *Recommended: Brightspace → Canvas, if you can get a free Canvas teacher account to test with; the
   Brightspace side is the one already proven on a real course.* **Ron, 2026-12-27: he is getting exports from the other LMSs.**

## Handoffs

Instructions for other sessions are in `docs/handoffs/`. Each is complete by itself. A session that finishes one records it in that
program's plan and in the table below.

| Handoff | Repo | May run beside the others? | State |
|---|---|---|---|
| `1-gamify-game-library.md` | GamifyPlus | Yes with 2; not with 3 (same repo) | ⚠️ built 2026-12-27 (Gamify+ 1.3.0); waits for Ron's hand test and Publish |
| `2-course-package-library.md` | CourseProject, then CourseConverterPlus | Yes | ready |
| `3-games-that-count.md` | GamifyPlus, LearningCore, CourseBuilder+ | After 1 | ready; question 3 has a default |
