# Go-live steps (a version just went live)

Done the day Ron says the version is live (or Partner Center shows "In the Microsoft Store" with no update in certification).
Example: HumanAnatomy+ 1.0.0, 2026-11-27 (SoftwarePlus commit "HumanAnatomy+ 1.0.0 live: its page, home tile and apps.json").

1. **The book's page** `SoftwarePlus\site\<folder>\index.html`: the facts line ("In testing" / "Coming to the Microsoft Store" →
   "On the Microsoft Store"), any section heading or sentence about testers or "coming", the When paragraph ("… is on the
   Microsoft Store, free (Start here and Part I): <a …>"). For a paid Part going live: it is on sale now (not "when the add-on
   is published"). Watch CRLF line endings when replacing text from a script.
2. **The home page** `site\index.html`: the book's tile in the PlusBooks list (`<li class="program">` with
   `images/icons/<folder>.png`, a one-line summary and `<span class="status status-live">Free on the Store</span>`), and the
   intro sentence's list of subjects.
3. **`site\apps.json`**: an entry `{ id, name, summary, icon, page, store }` (icon and page on `https://softwareplus.ai`, store on
   `https://apps.microsoft.com/detail/<Store ID>`), and the `updated` date. Parse it afterwards to be sure it is valid JSON.
4. **Deploy** (never by hand): `.\deploy.ps1 -Status` first, then
   `.\deploy.ps1 -Only <folder>,apps.json,index.html -Reason "<Book> <version> live: page, home tile, apps.json"`; check that
   `https://softwareplus.ai/apps.json` now has the Store ID.
5. **Tag** the commit that was submitted (its "submitted for certification" commit) `v<version>` and push the tag.
6. **Records:** `..\RELEASES.md` (Approved date — "by <date>" when Ron only noticed it later — and Status "Live — no changes";
   the previous version Superseded), the book's plan row and `CLAUDE.md`, the portfolio `..\CLAUDE.md` entry, `STORE-SUBMISSION.md`
   §12 boxes ☑.
7. **Ron:** Help ▸ Check for a new version in the Store copy; for a paid Part, the promotional codes for reviewers
   (`..\LearningCore\docs\REVIEWER-RECRUITING.md`) and a test purchase and refund.
