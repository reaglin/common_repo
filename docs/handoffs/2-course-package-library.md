# Handoff 2: one library that reads and writes course packages

**Repos:** `CourseProject` first, then `CourseConverterPlus`. **Why:** CourseConverter+ can read a course but cannot write one, so it
cannot convert yet; and six programs hold their own copy of the reader. Read `CourseConverterPlus\docs\PLAN.md` first.

## Facts from the code (2026-12-27)

- The shared reader is `CourseProject\src\CourseProject\Cartridge\`. CourseConverter+ has its own older copy plus the best quiz reader
  (`QtiReader.cs`) and hard-won notes on real exports (`docs\CARTRIDGE-NOTES.md`).
- The only writer is in CourseBuilder+, `PreseMaker\PreseMaker\Services\CommonCartridge\`. Its lower layer has no WinForms and lifts
  easily: `CcManifestWriter` (no ties), `CcHtmlRewriter` (needs AngleSharp), `CcPackageBuilder` and `Qti12CartridgeExporter` (tied to
  `QuizQuestion` and `CcExportModels`). `CommonCartridgeExportService` is tied to CourseBuilder+'s whole course model: **leave it there**.
- **It writes only Common Cartridge 1.3**; the version is fixed in the namespaces. Published documentation says Moodle (4.2 docs)
  imports 1.0 and 1.1, and Blackboard Learn 1.0 to 1.2. **So the version must be a choice.** Confirm against each LMS's current
  documentation before relying on this.
- `QuizQuestion` is also CourseBuilder+'s saved quiz format. Do not move or change it: give the library its own question type.

## Build, in this order

1. **A new package in the CourseProject repo, `Eaglin.CoursePackages`** (net10.0, no UI): a neutral course (sections, pages, files,
   links, quizzes, assignments, discussions), the reader, and the writer. Start the course type from CourseConverter+'s `CourseSite`.
   AngleSharp is allowed here; `Eaglin.CourseProject` itself has no packages now and stays that way.
2. **The writer takes a version**: 1.1, 1.2, 1.3. An assignment has its own type only in 1.3; in 1.1 and 1.2 it becomes a page, and the
   report says so.
3. **A conversion report**: every item, and whether it is the same, changed (how) or not carried (why). Nothing is dropped silently.
   This is CourseConverter+'s main promise.
4. **CourseConverter+ uses the package** and its website output still gives the same files for `samples\demo-course.imscc`.
5. **"Convert for…"** in CourseConverter+: Canvas, Moodle, Blackboard, Brightspace, each choosing the version and saying where the
   file goes in that LMS.

Do **not** move CourseBuilder+, Accessibility+, Alignment+ or Assessment+ onto the package now. Each moves with its next release.

## Done when

- Tests: read → write → read gives the same course, for each version; the output passes the published schema for its version;
  matching and ordering questions, missing answers and missing pictures are reported.
- The writer's output is compared with CourseBuilder+'s for the same content.
- ⚠️ **Only a real LMS proves it.** Give Ron a converted course and steps for importing it into a test course. Do not call an LMS
  supported before that; say "not tried yet" in the window.
