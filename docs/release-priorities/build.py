"""The PlusBook release priorities: what is live, what is waiting, and what goes to the Store next (Ron, 2026-12-18).

    python -I -X utf8 docs/release-priorities/build.py [--offline]

Ron: one new PlusBook a day until the backlog is cleared, and two updates a day to live books, in order of downloads; as
feedback comes in it may set the priorities. This writes docs/RELEASE-PRIORITIES.md from:
  - RELEASES.md (Microsoft Store table): each book's live version, the one in certification, the one prepared;
  - each book's repo: its version now (Directory.Build.props), and so its Learning Core (a book on core 3.6.x is 3.6.0);
  - docs/release-priorities/priorities.json (hand-kept): downloads from Partner Center, and Ron's day-by-day schedule;
  - softwareplus.ai, read-only over ssh (skipped with --offline): new and to-implement feedback per book, and answers to its
    reviewer questions.
The book list is SoftwarePlus/site/feedback/programs.js (every PlusBook, with its site folder). Generated: do not edit the page.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]            # ...\source\repos
HERE = Path(__file__).resolve().parent
SERVER = "ron@50.6.227.129"
REPO_ALIAS = {"Statistle": "Statsitle"}               # RELEASES.md names the repo by its code name; the folder is spelled so
STORE_ID = re.compile(r"\b9[A-Z0-9]{11}\b")

REMOTE = r'''
import json, sqlite3
out = {"feedback": {}, "answers": {}}
def ro(p):
    return sqlite3.connect("file:" + p + "?mode=ro", uri=True)
db = ro("/var/lib/softwareplus-feedback/feedback.db")
for program, status, n in db.execute("SELECT program, status, count(*) FROM feedback GROUP BY program, status"):
    out["feedback"].setdefault(program, {})[status] = n
db = ro("/var/lib/isso/comments.db")
for uri, n in db.execute("SELECT t.uri, count(*) FROM comments c JOIN threads t ON t.id = c.tid "
                         "WHERE t.uri LIKE '/%/review-questions/%' AND c.mode IN (1, 2) GROUP BY t.uri"):
    folder = uri.split("/")[1]
    out["answers"][folder] = out["answers"].get(folder, 0) + n
print(json.dumps(out))
'''


def books() -> list[tuple[str, str]]:
    """(folder, name) of every PlusBook, from the feedback form's list."""
    js = (ROOT / "SoftwarePlus" / "site" / "feedback" / "programs.js").read_text(encoding="utf-8")
    return re.findall(r'\["([a-z0-9-]+)",\s*"([^"]+)",\s*"plusbook"\]', js)


def releases() -> dict[str, dict]:
    """Per product name: repo, Store ID and its version rows, from RELEASES.md's Microsoft Store table."""
    text = (ROOT / "RELEASES.md").read_text(encoding="utf-8")
    store = text.split("## Microsoft Store", 1)[1].split("\n## ", 1)[0]
    out: dict[str, dict] = {}
    current = None
    for line in store.splitlines():
        if not line.startswith("|") or line.startswith("|---") or line.startswith("| Product"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 5:
            continue
        product, version, submitted, approved, status = cells[:5]
        if product:
            m = re.search(r"\*\*(.+?)\*\*", product)
            name = (m.group(1) if m else product.split("(")[0]).strip()
            name = name.split("→")[-1].strip()
            repo = re.search(r"`([^`]+)`", product)
            sid = STORE_ID.search(product)
            current = out.setdefault(name, {"repo": "", "store_id": "", "rows": []})
            current["repo"] = current["repo"] or (repo.group(1) if repo else "")
            current["store_id"] = current["store_id"] or (sid.group(0) if sid else "")
        if current is not None and version:
            current["rows"].append({"version": version, "submitted": submitted, "approved": approved, "status": status})
    return out


def repo_version(repo: str) -> str:
    if not repo:
        return ""
    folder = ROOT / REPO_ALIAS.get(repo, repo).replace("\\", "/")
    props = folder / "Directory.Build.props"
    if props.exists():
        text = props.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"<Version>([^<]+)</Version>", text)
        if m:
            v = m.group(1).strip()
            ref = re.fullmatch(r"\$\((\w+)\)", v)          # <Version>$(StatistleVersion)</Version>
            if ref:
                m2 = re.search(rf"<{ref.group(1)}>([^<]+)</{ref.group(1)}>", text)
                v = m2.group(1).strip() if m2 else ""
            return v
    return ""


def server() -> dict:
    r = subprocess.run(["ssh", "-o", "BatchMode=yes", SERVER, "sudo", "-n", "python3", "-"],
                       input=REMOTE, capture_output=True, text=True, encoding="utf-8", timeout=60)
    if r.returncode != 0:
        print(f"release-priorities: the server did not answer; feedback columns left blank ({r.stderr.strip()[:200]})")
        return {"feedback": {}, "answers": {}}
    return json.loads(r.stdout)


def state(rows: list[dict]) -> dict:
    """The newest version in each state."""
    s = {"live": "", "live_date": "", "cert": "", "cert_date": "", "prepared": ""}
    for r in rows:
        st = r["status"]
        short = re.sub(r"\s*\(.*", "", st)
        if st.startswith("Live"):
            d = re.search(r"\d{4}-\d{2}-\d{2}", r["approved"] or "")
            s["live"], s["live_date"] = r["version"], (d.group(0) if d else r["approved"])
            s["changed"] = "changed since" in short
        elif st.startswith("In certification"):
            s["cert"], s["cert_date"] = r["version"], r["submitted"]
        elif st.startswith("Prepared"):
            s["prepared"] = r["version"]
    return s


def core_of(version: str) -> str:
    """A book on Learning Core 3.6.x ships as 3.6.0: its core minor is its own major.minor (from 3.6 on)."""
    m = re.match(r"(\d+)\.(\d+)", version or "")
    if not m:
        return ""
    major, minor = int(m.group(1)), int(m.group(2))
    return f"{major}.{minor}" if (major, minor) >= (3, 6) else "before 3.6"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--offline", action="store_true", help="do not read feedback from softwareplus.ai")
    a = ap.parse_args()
    pri = json.loads((HERE / "priorities.json").read_text(encoding="utf-8"))
    rel = releases()
    live = server() if not a.offline else {"feedback": {}, "answers": {}}
    dl = pri.get("downloads", {})

    rows = []
    for folder, name in books():
        r = rel.get(name) or next((v for k, v in rel.items() if k.replace(" ", "") == name.replace(" ", "")), None)
        st = state(r["rows"]) if r else {"live": "", "live_date": "", "cert": "", "cert_date": "", "prepared": ""}
        fb = live["feedback"].get(folder, {})
        d = dl.get(name, {})
        rows.append({
            "name": name, "folder": folder, "repo": (r or {}).get("repo", ""), "store_id": (r or {}).get("store_id", ""),
            **st, "repo_version": repo_version((r or {}).get("repo", "")),
            "downloads": d.get("count"), "dl_as_of": d.get("as_of"), "rank": d.get("rank"),
            "fb_new": fb.get("new", 0), "fb_impl": fb.get("implement", 0), "answers": live["answers"].get(folder, 0),
        })

    def key(x):   # Ron's rank first, then downloads, then feedback waiting
        return (x["rank"] is None, x["rank"] or 0, -(x["downloads"] or 0), -(x["fb_new"] + x["fb_impl"]), x["name"].lower())

    known = {n for _, n in books()}
    for name, r in rel.items():   # a product in RELEASES.md that looks like a PlusBook but has no feedback entry
        if name not in known and any(not x["status"].startswith(("Superseded", "Withdrawn")) for x in r["rows"]) and r["repo"] and (ROOT / REPO_ALIAS.get(r["repo"], r["repo"]) / "content").is_dir():
            print(f"release-priorities: {name} ({r['repo']}) is not in programs.js: its feedback cannot be counted")
    live_books = sorted([x for x in rows if x["live"]], key=key)
    waiting_new = sorted([x for x in rows if not x["live"]], key=lambda x: (not x["cert"], not x["prepared"], x["name"].lower()))

    def cell(v):
        return "" if v in (None, "") else str(v)

    L = [f"# PlusBook release priorities",
         "",
         f"Generated {date.today().isoformat()} by `docs/release-priorities/build.py` from `RELEASES.md`, each book's repo, "
         "`docs/release-priorities/priorities.json` (downloads, Ron's schedule) and softwareplus.ai (feedback, reviewer answers). "
         "**Do not edit**: change those and run it again.",
         "",
         "Ron (2026-12-18): **one new PlusBook a day** until the backlog is cleared, and **two updates a day** to live books, in "
         "order of downloads; feedback may later set the order. A book on Learning Core 3.6.x ships as 3.6.0, so a live version "
         "below 3.6 runs an older engine.",
         "",
         "## Schedule",
         "",
         "| Date | Updates | New | Note |",
         "|---|---|---|---|"]
    for s in pri.get("schedule", []):
        L.append(f"| {s['date']} | {', '.join(s.get('updates', [])) or '—'} | {', '.join(s.get('new', [])) or '—'} | {s.get('note', '')} |")
    L += ["",
          "## Live books, in update order",
          "",
          "Rank is Ron's; then downloads (Partner Center), then feedback waiting. *Repo* is the version in the repo now: when it is "
          "above the live one, an update is ready to build or already prepared.",
          "",
          "| # | Book | Live | Engine | In certification | Prepared | Repo | Downloads | Feedback new / to do | Reviewer answers |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for i, x in enumerate(live_books, 1):
        dls = f"{x['downloads']:,} ({x['dl_as_of']})" if x["downloads"] is not None else "—"
        L.append(f"| {x['rank'] or ''} | {x['name']} | {x['live']}{' · changed since' if x.get('changed') else ''} "
                 f"({cell(x['live_date'])}) | {core_of(x['live'])} | {cell(x['cert'])} | {cell(x['prepared'])} | "
                 f"{cell(x['repo_version'])} | {dls} | {x['fb_new']} / {x['fb_impl']} | {x['answers'] or ''} |")
    L += ["",
          "## Not live yet: the new-book backlog",
          "",
          "| Book | In certification (submitted) | Prepared | Repo | Feedback new / to do | Reviewer answers |",
          "|---|---|---|---|---|---|"]
    for x in waiting_new:
        cert = f"{x['cert']} ({x['cert_date']})" if x["cert"] else ""
        L.append(f"| {x['name']} | {cert} | {cell(x['prepared'])} | {cell(x['repo_version'])} | {x['fb_new']} / {x['fb_impl']} | "
                 f"{x['answers'] or ''} |")
    missing = [x["name"] for x in live_books if x["downloads"] is None]
    if missing:
        L += ["", f"Downloads not recorded yet: {', '.join(missing)}. Read them in Partner Center (Analytics ▸ Acquisitions) and "
                  "put them in `priorities.json`."]
    out = ROOT / "docs" / "RELEASE-PRIORITIES.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    print(f"{out}: {len(live_books)} live, {len(waiting_new)} not live")


if __name__ == "__main__":
    main()
