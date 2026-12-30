# Partner Center, field by field (as it was on 2026-11-27)

Partner Center changes; when a field below has moved or a new one appears, update this file.

Start: `https://partner.microsoft.com/en-us/dashboard/apps-and-games/overview`. A product's page:
`…/dashboard/products/<Store ID>/overview`. Pages load slowly: wait 5–8 s after a navigation, then use `find` or
`get_page_text`; radios and file inputs are hidden, so act on them by `find` refs. Save buttons are often off-screen:
`scroll_to` the ref first.

## Add-on

1. Product ▸ **Add-ons** (`…/products/<app ID>/addons`) ▸ **Create a new add-on** ▸ **Durable** ▸ Product ID
   `partN-<short-title>` (the Windows Phone 8.1 warning about hyphens does not matter) ▸ **Create add-on**. The page now shows
   **Store ID: 9…** — record it.
2. **Start your submission** ▸ five parts:
   - **Properties:** lifetime **Forever** (preset); content type **Electronic software download** (a native select: set it with
     `form_input`); privacy **Yes** + `https://softwareplus.ai/<folder>/privacy/`; Website `https://softwareplus.ai/<folder>/`;
     Support contact `https://softwareplus.ai/<folder>/help/` (no phone or address — never Ron's email); **Save**.
   - **Pricing and availability:** markets, visibility ("Can be displayed in the parent product's listing") as they come; Market
     groups ▸ Default ▸ Base price: Currency — click the box, then `find` the option **USD - United States** and click it (typing
     fails: spaces are dropped); Retail price **14.99** the same way; **Save draft**.
   - **Age ratings:** a live parent's rating is copied — **Continue**. A parent never published: choose "This add-on does not
     require more restrictive ratings than its parent product" ▸ **Save**.
   - **Store listings:** **Add/remove languages ▸ Manage additional languages** ▸ search **English** (a search with brackets
     finds nothing) ▸ `find` the label **English (United States)** and click it ▸ **Update** ▸ **Save** ▸ open **English (United
     States)**: product name (e.g. `Part II · Harmony in Motion`), description (≤ 200 characters), the 300 × 300 icon through the
     hidden file input (`file_upload`) ▸ **Save**.
   - **Submission options:** Publish as soon as possible (default).
3. Submit is refused, with the reason shown, while: the tax and payout profile is not accepted ("You need to update your tax and
   payout information before you can charge money"), or the parent app is not published ("You can't submit this add-on until
   its parent app has been published").

## App — new product (first submission)

Overview ▸ the submission's sections (the overview lists each with Not started/Complete):
- **Pricing and availability:** All markets, Public, "available and discoverable" (defaults) unless the book's §9 says
  otherwise; Base price USD - United States / **0**; **Save draft**.
- **Properties:** category **Education** (`form_input`), subcategory **Instructional tools** (value `InstructionalTools`); privacy
  select "Yes, my product uses personal information" + **Provide privacy policy URL** + the URL; website and support as above;
  declarations: keep the defaults, tick **generative AI** (books with the optional Ask the AI); purchases outside the Microsoft
  commerce system unticked; Recommended memory **4 GB** (the second Memory select); **Save**.
- **Age ratings:** "All Other App Types"; Downloaded content No; User interaction No; Online content **Yes** (the optional AI) →
  Violence, Sexuality, Language, Controlled substances No; Age-restricted products No; Location No; **Digital goods Yes** (a
  paid Part) → the *random items / loot boxes* question that appears: **No**; Cash rewards No; Browser No; **Educational Yes**;
  Ratings board/physical media No ▸ **Preview ratings** (expect 3+ / Everyone, "In-App Purchases") ▸ the IARC terms box and
  **Save** are **Ron's**. A new question appearing moves the others: re-check all answers on a screenshot after each.
- **Packages:** Ron uploads; it must read *Validated*.
- **Store listings:** English (United States) comes from the package. Product name is a select (already right). Description
  (typing with `\n` keeps paragraphs), What's new (Microsoft: leave blank on a first submission), **features**: first box, then
  for each next one press `Tab Tab Return shift+Tab shift+Tab` (moves to Add more, adds a box, returns to it) and type;
  screenshots and captions as in SKILL.md §3; logos: 9:16 poster `PosterArt-720x1080.png`, 1:1 box art `BoxArt-1080x1080.png`,
  1:1 app tile icon 300 × 300 `StoreLogo-300x300.png` (each through its hidden file input); super hero art left empty; short
  description; keywords: click the box, Escape (closes the AI suggestions), type each and Return; copyright; Developed by
  `Ron Eaglin` ▸ **Save**.
- **Supplemental info ▸ Additional Testing Information:** §10 ▸ Save description.
- **Submit for certification** (Ron's word). A free app is not held by the tax/payout review.

## App — update (an existing product)

Overview ▸ **Start update** (wait ~10 s; a "Submission N" draft copies the live one). Usually only:
- **Age ratings ▸ Edit** if the release adds a purchase (digital goods Yes, loot boxes No) ▸ Preview ▸ Ron's box.
- **Packages:** Ron uploads the new `.msixupload` in place of the old.
- **Store listings:** What's new, description, short description, features, screenshots (replace) and captions; check the
  search terms (one 1.0.0 shipped with none).
- **Additional Testing Information** if the release changes what testers should try (it is per product, not per submission).

## Things that went wrong once

- (2026-12-02) Several 2.0 uploads: the search-terms box of a live listing was sometimes **empty** although 1.0 had keywords; read
  `he-select` values before assuming they carried over.
- (2026-12-02) Uploading screenshots one after another through the tabpanel's empty input, one of ten was silently dropped. Check
  the order afterwards: each `img` in the tabpanel is a data URL, and `src.length*3/4` is the file size + ~18 bytes — compare with
  the files on disk, then re-seat slots through their own hidden inputs (image ref + 1) to restore the order.
- (2026-12-02) Replacing an existing slot's image (its hidden input) drops that slot's caption: re-caption every replaced slot.
- (2026-12-02) Features in a live listing: focus each input by script (`input[type=text]`[i]`.focus(); .select()`) and type over
  it; then `Tab Tab Return shift+Tab shift+Tab` from the last to add more.
- (2026-12-02) IARC by script: `document.querySelector('input[name="question#1193"][value="2629"]').click()` (Yes to online
  content) etc.; the sub-questions 775/789/817/805 appear only after 1193 Yes. The terms box is at the summary page's foot.

- (2026-12-03, Robotics+ new product) The IARC questionnaire has **no Save draft once every question is answered**: the button
  becomes *Preview ratings*, and leaving the summary page without its terms box and Save may lose the answers (the overview shows
  Age ratings *In Progress*). Leave Ron's box on the summary page in its own tab, and do the other sections in a second tab.
  *Edit* on the summary keeps the answers within the session.
- (2026-12-03) IARC question ids for a new app: 1109 type (2558 All other), 1152 downloaded No 2618, 1188 user sharing No 2628,
  1193 online Yes 2629 (→ 775 No 1835, 789 No 1863, 817 No 1919, 805 No 1895), 1037 age-restricted No 2370, 1194 location No
  2632, 1195 digital goods No 2334 (Yes 2333), 1375 cash rewards No 2940, 1196 browser No 2223, 1197 educational Yes 2633.
  Select inputs with `input[name="question#1193"][value="2629"]` (the `#` in the name breaks an unquoted selector).
- (2026-12-03) Properties' subcategory select fills only after the category changes; set category, then subcategory value
  `InstructionalTools` with `form_input`. Recommended memory is `select[name=RamRecSelect]`, value `m04` (4 GB).
- (2026-12-03) A new listing's screenshots render lazily: images below the fold are not in the DOM as `img` until scrolled to,
  so the size check reads fewer than were uploaded. Scroll the tabpanel through (script: `scrollTo` in steps with pauses) before
  reading `src.length*3/4 - 18`. Uploading one file per call to the tabpanel's own file input (the ref stays the same after each
  upload) with 4–5 s between kept all ten in order this time.
- (2026-12-03) Captions by script worked cleanly: `[...tabpanel.querySelectorAll('he-button')].filter(b=>/Add image caption/.test(b.textContent))[0].click()`
  opens the first uncaptioned slot's dialog; `find` its textbox and OK (OK = textbox ref + 1), type, OK, wait 2 s; check the image
  in the dialog against the caption with a screenshot.
- (2026-12-03) Testing information: `ctrl+a` pressed in the empty textarea typed a literal "a" at the start. Check the first
  characters after typing; fix with `setSelectionRange(0,1)` and Delete. Saved text shows no "Successfully saved"; reload the
  page to confirm it stayed.
- A file upload of ten screenshots in one call kept one.
- Caption dialogs opened in quick succession: some never opened, the typed text went nowhere and an OK click landed in
  another field. One dialog per step, `find` its textbox and OK refs, wait 2 s after OK.
- Coordinates go stale after each added feature or uploaded image; prefer refs from `find`.
- Closing your last tab removes the tab group; call `tabs_context_mcp` with `createIfEmpty` again.
- (2026-12-12, AI+) Keywords: Partner Center silently refuses a keyword that repeats the product name ("artificial intelligence" for ArtificialIntelligence+). The first keyword typed right after clicking the box can also be lost; check the chips. Screenshot captions: open each dialog by script with the leaf span: `[...panel.querySelectorAll('span')].filter(e=>!e.children.length&&e.textContent.trim()==='Add image caption')[0].click()` (clicking the he-button wrapper does nothing). The Store listing language appears only after a package is uploaded. Keep the IARC preview open in its own tab for Ron while working in a second tab.
- (2026-12-15, HSBiology+/HSPhysics+/HSEarthScience+ 3.0.1) A **new IARC question 1374 (loot boxes / random items)** follows
  1195 Yes: answer No = **2930**; then 1375 = 2940, 1196 = 2223, 1197 = 2633. Result for a book with paid Parts: 3+ / Everyone /
  PEGI 3, "In-App Purchases".
- (2026-12-15) `file_upload` is capped at **10 MB**: packages (80–90 MB) are always Ron's upload. Wait for his upload before the
  listing — the English listing appears only once a package is in.
- (2026-12-15) A screenshot that is still uploading when the next is sent can leave its slot empty (Physics slot 8). The JS size
  check shows it missing; upload that file again through **that slot's own hidden file input** (each slot has one, listed by
  `find` "file inputs inside the screenshot slots") — it lands in place, order kept. A wrong image in a slot (Biology slot 9) is
  fixed the same way and kept its caption this time.
- (2026-12-15) Creating add-ons: `addons/new?appid=<StoreID>`, click the **Durable** radio by its `find` ref (a script `click()` on
  the radio did not select it), type the product ID (the "Windows Phone 8.1" warning about hyphens is harmless), Create add-on;
  the new add-on's Store ID is in the URL it opens (`/products/<ID>/overview`).
- (2026-12-17, HSHistory+) **Additional Testing Information holds at most 6,000 characters** (`textarea.maxLength`); check the length before typing and trim the sheet's §10 to fit. Screenshots one file per call to the panel's input with 5 s waits kept all nine in order; captions by the leaf-span script, one dialog each, image zoomed to check.
- (2026-12-18, HSMathematics+) **Submission options has no notes box**: its "Notes for certification" only points to Additional Testing Information, so the PlusBook-family note (each book a separate course on a shared engine; the HS series) goes there, as a paragraph of §10. Text set by script (native value setter + input/change events, then a real keystroke at the end) saved and survived a reload; features set the same way, one `Add more` click per extra box.
- (2026-12-21, HSBiology+ update) **Screenshots replaced in place**: give each existing Desktop slot's own file input (`find` lists them by caption; they read "disabled" but take the file) one PNG; the caption stays with the slot, and the data-URL size of each slot's `img` matches the file. The empty **16:9 Super hero art** slot takes `store/images/HeroImage-1920x1080.png`. **Keywords** typed as chips (Return after each) showed all seven, but after Save and a reload the box was empty again: check the live listing, and do not spend time retyping.
