"""Record a book (HS or college)'s move to Learning Core 3.5 in its plan, hand-test guide and CLAUDE.md.
usage: python docs35.py <repo dir> <book name> <version> <core> <review text file> <extra hand-test steps file or ->"""
import re, sys

def site_folder(repo, content_folder):
    """The book's folder on softwareplus.ai: LearningProgram.SiteFolder in its source, else the content folder."""
    import re as _re
    for cs in repo.glob("src/**/*.cs"):
        if "/obj/" in cs.as_posix() or "/bin/" in cs.as_posix():
            continue
        m = _re.search(r'SiteFolder\s*=\s*"([^"]+)"', cs.read_text(encoding="utf-8", errors="ignore"))
        if m:
            return m.group(1)
    return content_folder

def exe_name(repo):
    """The program's exe name: the AssemblyName (or project name) of the WinExe project under src/."""
    import re as _re
    for cs in sorted(repo.glob("src/*/*.csproj")):
        t = cs.read_text(encoding="utf-8", errors="ignore")
        if "WinExe" in t:
            m = _re.search(r"<AssemblyName>([^<]+)<", t)
            return m.group(1) if m else cs.stem
    return None
from pathlib import Path

repo, name, ver, core, review_file, extra_file = Path(sys.argv[1]), *sys.argv[2:7]
review = Path(review_file).read_text(encoding="utf-8").strip()
extra = "" if extra_file == "-" else Path(extra_file).read_text(encoding="utf-8").rstrip() + "\n"
folder = next(repo.glob("content/*/manifest.json")).parent.name
site = site_folder(repo, folder)
import datetime, json as _json
date = datetime.date.today().isoformat()
_man = _json.loads(next(repo.glob("content/*/manifest.json")).read_text(encoding="utf-8"))
blue = "Standards, Reference, Resources" if (repo / "content" / folder / "standards-map.json").exists() else "Reference, Resources"
# a Part sells only with a real add-on ID (not a placeholder) and when it is not held back
paid = any(isinstance(p, dict) and p.get("addOn") and not re.search(r"PENDING|PLACEHOLDER|TODO|^0+$", str(p.get("addOn")), re.I)
           and not p.get("heldBack") and p.get("status") not in ("in-development", "coming-later") for p in _man.get("parts", []))
if paid:
    extra = ("6. Open a locked Part's item (in a copy that can buy): beside **Unlock … in the Microsoft Store** is **I have a promotional "
             "code…** (Learning Core 3.5.5), which opens the Microsoft Store app (profile picture ▸ Redeem code or gift cards).\n") + extra
exe = next((p.stem for p in repo.glob("src/*.App/*.csproj")), None)
proj = (repo / "src").glob("*.App/*.csproj")
asm = None
for cs in proj:
    m = re.search(r"<AssemblyName>([^<]+)<", cs.read_text(encoding="utf-8"))
    asm = m.group(1) if m else cs.stem

def rw(path, fn):
    s = path.read_text(encoding="utf-8")
    nl = "\r\n" if "\r\n" in s else "\n"
    t = fn(s.replace("\r\n", "\n"))
    path.write_text(t.replace("\n", nl), encoding="utf-8", newline="")

asm = exe_name(repo) or asm

# --- plan
rows = [
    f"| W.21 | Tabs in three colored groups in flow order; Next ▸ / ◂ Previous through Learn → Example → Laboratory → Exercise → Review → next item; an empty Laboratory invites a contribution (Learning Core 3.5, Ron 2026-12-15) | inherited from Learning Core {core} | ⚠️ built {date} by Claude; Ron: hand-test round \"{ver}\" |",
    f"| W.22 | Contribute… on the Feedback tab; instructors' contributions on their tabs, read live from `softwareplus.ai/{site}/contributions.json` with the bundled `content/{folder}/contributions.json` as fallback; privacy page section \"Contributions from instructors\" | Learning Core {core}; privacy page in SoftwarePlus (deployed with the release) | ⚠️ built {date} by Claude; Ron: hand-test round \"{ver}\" |",
    f"| C.35 | Claude review of Astra's prepublication work (three-AI rule) before 3.5 | {review} |",
]
def plan(s):
    lines = s.split("\n")
    ws = [i for i, l in enumerate(lines) if re.match(r"\| W\.\d", l)]
    if ws:
        at = ws[-1] + 1
    else:
        tbl = [i for i, l in enumerate(lines) if l.startswith("| ") and not l.startswith("|---")]
        at = tbl[-1] + 1 if tbl else len(lines)
        if not ws and not tbl:
            lines[at:at] = ["", "## Learning Core 3.5 ({date})", "", "| # | Task | Done when | Status |", "|---|---|---|---|"]
            at += 5
    # fit the rows to the table they go into: a college plan's tables are often "| # | Task | Done when |" (3 columns), where the
    # "where it comes from" and the status cells go together in "Done when"
    head = next((lines[i] for i in range(at - 1, -1, -1) if lines[i].startswith("| #")), "| # | Task | Done when | Status |")
    ncols = head.strip().strip("|").count("|") + 1
    fitted = []
    for r in rows:
        cells = [c.strip() for c in r.strip().strip("|").split(" | ")]
        if len(cells) > ncols:
            cells = cells[:ncols - 1] + ["; ".join(cells[ncols - 1:])]
        cells += [""] * (ncols - len(cells))
        fitted.append("| " + " | ".join(cells) + " |")
    lines[at:at] = fitted
    return "\n".join(lines)
rw(repo / "docs" / "DEVELOPMENT-PLAN.md", plan)

# --- hand-test round
rnd = f"""
---

## Round — {ver} on Learning Core 3.5 ({date})

Open `manual-test\\{asm}.exe` (already built: version {ver}, Learning Core {core}), sign in, open the book's first item.

1. The tabs are in three colored groups and every word fits inside its tab: green **Learn, Example, Laboratory, Exercise,
   Review**; blue **{blue}**; amber **My notes, Feedback, Ask the AI, Print**. Hover a tab: the tooltip
   starts with "For learning", "Course and references" or "Your notes and tools".
2. On Learn press **Next: Example ▸** (or Alt+Page Down): it goes through the learning tabs, skipping any marked "–", and on
   Review reads **Next item: … ▸**. **◂ Previous** walks back. Open **My notes**: the Next button reads **Resume: …**.
3. Under the Example and the Exercise, a line in italics: "Teach with this book? Add an example (an exercise) of your own for this
   page: Feedback tab ▸ Contribute…". A "Laboratory –" tab says "No laboratory exercise for this item. You can contribute
   laboratory or other exercises from the Feedback tab (Contribute…)."
4. **Feedback ▸ Contribute…** opens softwareplus.ai/contribute/ saying "To {name} {ver}, page …, <the title>." (Do not send it.)
5. Help ▸ About and the window title say {ver}.
{extra}"""
def mt(s):
    # newest round first: before the first round heading ("## Round …", "## Book round …") or the first rule
    m = re.search(r"\n---\n|\n## (?:Book |Hand-test )?[Rr]ound", s)
    at = m.start() if m else len(s)
    return s[:at] + "\n" + rnd.rstrip() + "\n" + s[at:]
rw(repo / "docs" / "MANUAL-TESTING.md", mt)

# --- CLAUDE.md
def cl(s):
    t, n = re.subn(r"(Learning ?Core[`*\s]*)3\.4\.4", rf"\g<1>{core}", s, count=1)
    if n == 0:
        t, n = re.subn(r"3\.4\.4", core, s, count=1)
    if n == 0:
        # no core version named: add a status line after the "## Status" heading (or say so)
        line = (f"**{ver} on Learning Core {core} ({date})**: the 3.5 parts in the book's own window (W.21 tab groups and Next/Previous "
                f"through the learning tabs, W.22 Contribute… and instructors' contributions; LearningCore `docs/OWN-WINDOW-3.5.md`). "
                f"⚠️ Ron: hand-test round \"{ver}\" in `docs/MANUAL-TESTING.md` (`manual-test\\{asm}.exe`).")
        t, n = re.subn(r"(\n## Status\n\n)", lambda m: m.group(1) + line + "\n\n", s, count=1)
        if n == 0:
            print("WARNING: CLAUDE.md names no Learning Core version and has no '## Status' heading: add the core version by hand")
    return t
rw(repo / "CLAUDE.md", cl)
print(f"{name}: plan rows, round '{ver}', CLAUDE.md core -> {core}; exe {asm}")
