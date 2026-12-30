# Handoff 3: games that count, in the books and in the LMS

**Repos:** `GamifyPlus`, then `LearningCore` (shared with other sessions: stage only your files), then `PreseMaker`. Do it after
Handoff 1. **Why:** the PlusBooks have a link to Gamify+ that cannot work with a real game.

## Facts from the code (2026-12-27)

- Gamify+ writes `GP1|name|game|8/10|date|code`: six parts, signed with a key made for that game
  (`Core/Verify/CompletionCode.cs`, `gametypes/_shared/gp-runtime.js`; the two are tested against each other).
- A book reads seven parts, prefix `GM1`, signed with the class code (`ReportSigning.cs`, `GamifyResultVerifier.cs`). So no real
  Gamify+ line is accepted, whatever the prefix.
- A book exports `gamify-plus-deck/1` (`Learning.Core\Integrations\GamifyExporter.cs`); nothing in Gamify+ reads it.
- `[[game: file | title]]` works in a book's content, but no book uses it, and by default the game opens in the browser.
- CourseBuilder+'s SCORM package reports module and quiz pages only, never a game.

## Build

1. **Gamify+ stays the source of the format.** The book learns to read the real six-part `GP1` line. The game's own key must never be in
   a public page or book in a form that signs other games' results. Decide how the book checks the signature, write the options and what
   each does *not* prove, and **ask Ron before building** that part. Never change the existing six-part format: codes already handed in
   must still check.
2. **Open a book's deck in Gamify+**: File ▸ Open a deck from a PlusBook… → choose the game types that fit → games in a group named for
   the module. Read the exporter's real output in a test, not a copy of it.
3. **`GP.report(score, max)`** for imported games (Gamify+ plan 8.6d), and add it to the starter kit from Handoff 1.
4. **Scores to the LMS**: a game exported as a SCORM 1.2 package that reports its score. Start from `PreseMaker\...\Services\Scorm`.
5. **The first game in a book:** Dependence in Statistics+, as practice (Ron's default until he says otherwise), shown inside the book.

## Done when

- A test takes a line made by the shipped game script and the book accepts it; a changed score, name or game is refused.
- A deck exported from a real book opens and every game in it can be played.
- Hand-test steps for Ron, including one real LMS import of the SCORM package.
- `LearningCore\docs\INTEGRATIONS.md` says only what works.
