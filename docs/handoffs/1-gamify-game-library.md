# Handoff 1: Ron's game library in Gamify+, by class, published as a catalog

**Repo:** `GamifyPlus` (version 1.3.0). **Why** (Ron, 2026-12-27): *"I created a large number of games with Claude, I would really like
to be able to bring these in as games inside Gamify+ and be able to organize them by class. Gamify should be git enabled to allow me to
publish the game catalog as a Github page, organized that way."*

1.2.0 is packaged from `bf60615` and waits for Ron to submit it. Change the version to 1.3.0 before anything else, and do not touch
`artifacts\`.

## Already built: do not build it again

- **Import** one page from a file, pasted code or a web address: `Core/Import/` (`PageCheck`, `PageFixes`, `GameImport.Into`), the
  Import window. claude.ai links are refused on purpose, with an explanation.
- **Groups** (`Core/Domain/GameGroup.cs`): every game is in one; each is a heading on the website's front page.
- **Publish to GitHub Pages** (`Core/Publish/`), and the site itself (`Core/Site/SiteBuilder.cs`, one `index.html` and `games/`).

## The games

**They are already collected**, in `GamifyPlus\library\` (a private repository): read its `README.md`. `tools\build-library.cs` builds
them into Gamify+ files, one group per class, and both files are in Ron's `Documents\GamifyPlus\Game Files`. So this handoff is about
the features, not the collecting. The model for the catalog is Ron's **Classroom Game Shelf**
(https://claude.ai/artifact/Jf5s9dhoULSEnhKJhKgt75). Games marked private there stay out of anything public until Ron says otherwise.

## Build

**A. Import many at once.** Import a game ▸ choose several files. One list: each file, what the check said in words, its name and
description (editable), and its class. Import the ones ticked. A refused file stays in the list with its reason and never stops the
others. Fix two wrong answers of `PageCheck` first, each with a test:
code shown inside a question (`<script src="app.js">` in a string) is not a file the page needs, and a library carried inside the page
that merely contains `fetch` (three.js) does not make it need the internet. Same core for a command line, `--import-folder <folder> <file.gamify>`, so it can be tested.

**B. A group can be a class.** Give `GameGroup` an optional **Course code** (EGN 3443); the name is the course title. Old files open
unchanged. Say "group" for the general thing and show the code wherever the group is shown. No second kind of container.

**C. The catalog.** On the website:
- Front page: the classes in order with code, title and each game's name and description, like the Shelf, and a search box that works
  from a disk (LMS-2-Website's `Core/Site/SiteAssets.cs` has one).
- **One page per class**, with an address a teacher can give one class (`egn3443/`). It lists only that class's games.
- Existing game addresses stay the same: links already given to students must keep working.
- Accessible: headings in order, keyboard, 4.5:1 contrast, light and dark.

**D. The starter kit.** Help ▸ **Make a game with Claude**: a page with instructions to copy into Claude, so the page it makes imports
cleanly. It must ask for: one HTML file; no web fonts, libraries or network calls; every action possible by clicking alone; the
questions in one list at the top; explanations with each answer; a phone-width layout; light and dark. Write it once in
`gametypes/_shared/` like the other prompts. Leave score reporting to Handoff 3.

## Done when

- Tests cover: a mixed folder (good, needs the internet, refused); an old `.gamify` opening unchanged; class pages; unchanged game
  addresses. All existing tests pass (628 on 2026-12-27).
- The whole `library\` folder imports in one go, with every page accepted, and each built game opens and starts in headless Chrome
  with no script error and no request to the internet (true of 21 of the 22 on 2026-12-27; one is refused until A is fixed).
- UX review (`ux-reviewer`), hand-test copy, steps in `docs/MANUAL-TESTING.md`, rows in the plan.
- **Do not publish.** Ron presses Publish; tell him which games become public.
