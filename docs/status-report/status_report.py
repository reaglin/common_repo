"""Morning status report (Ron, 2026-12-20: "run a status report by looking at the site each morning at 5AM").

A plain script, no AI: Windows Task Scheduler runs it daily at 5 AM (task "SoftwarePlus morning status report").
It reads ..\\..\\RELEASES.md (every Microsoft Store product's newest row: Store ID, version, status) and
..\\..\\SoftwarePlus\\site\\apps.json (the programs listed on softwareplus.ai), then looks at the public pages:

- a product "In certification" whose Microsoft Store page now loads has GONE LIVE (a product not yet published gets
  "product not found", HTTP 410);
- a live product whose Store listing's last-update date changed since the last run was UPDATED (an update went live);
- every program page on softwareplus.ai should answer 200.

It writes ..\\STATUS-REPORT.md (newest report on top of a short history) and remembers the Store dates in state.json.
When something changed it shows a Windows notification. Partner Center itself needs Ron's sign-in, so certification steps
and failure notices are not seen here.

Run by hand:  python docs\\status-report\\status_report.py      (add --no-toast to skip the notification)
"""
from __future__ import annotations

import datetime as dt
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent                      # C:\Users\Ron\Source\repos
RELEASES = ROOT / "RELEASES.md"
APPS = ROOT / "SoftwarePlus" / "site" / "apps.json"
REPORT = ROOT / "docs" / "STATUS-REPORT.md"
STATE = HERE / "state.json"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) status-report"
STORE_ID = re.compile(r"\b9[0-9A-Z]{11}\b")


def fetch(url: str, timeout: int = 30) -> tuple[int, str]:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:  # network down, timeout
        return 0, str(e)


def products() -> dict[str, dict]:
    """The newest row of each Microsoft Store product in RELEASES.md (the Store table only: rows before the Google Play table)."""
    out: dict[str, dict] = {}
    name = sid = None
    text = RELEASES.read_text(encoding="utf-8")
    store_part = re.split(r"\n#+ .*Google Play", text, maxsplit=1)[0]
    for line in store_part.splitlines():
        if not line.startswith("| ") or line.startswith("|---") or line.startswith("| Status"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 5:
            continue
        first, version, submitted, approved, status = cells[0], cells[1], cells[2], cells[3], cells[4]
        m = re.search(r"\*\*(.+?)\*\*", first)
        if m:
            name = m.group(1)
            s = STORE_ID.search(first)
            sid = s.group(0) if s else (out.get(name, {}).get("id"))
        elif first:
            continue
        if not name:
            continue
        p = out.setdefault(name, {"name": name, "id": sid})
        if sid and not p.get("id"):
            p["id"] = sid
        if re.search(r"\d{4}-\d\d-\d\d", approved) or status.lower().startswith(("live", "superseded \u2014 was live", "superseded (tagged")):
            p["had_live"] = True          # an earlier (or this) version reached the Store
            p["live_version"] = version
        p.update(version=version, submitted=submitted, status=re.sub(r"\s*\(.*", "", status).strip() or status[:40])
    return out


def store_page(sid: str) -> tuple[str, str | None]:
    """The Store's own product endpoint (what the Store app and winget read): 200 with the listing for a published
    product, 404 for one not published yet. The HTML pages at apps.microsoft.com block repeated requests (403)."""
    time.sleep(1.5)
    code, body = fetch(f"https://storeedgefd.dsx.mp.microsoft.com/v9.0/products/{sid}?market=US&locale=en-us&deviceFamily=Windows.Desktop")
    if code == 200:
        m = re.search(r'"LastUpdateDateUtc":"([^"]+)"', body)
        return "live", (m.group(1) if m else None)
    if code == 404:
        return "not found", None
    return f"error {code}", None


def toast(title: str, body: str) -> None:
    ps = (
        "[Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] | Out-Null;"
        "$x = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02);"
        "$t = $x.GetElementsByTagName('text');"
        f"$t.Item(0).AppendChild($x.CreateTextNode({json.dumps(title)})) | Out-Null;"
        f"$t.Item(1).AppendChild($x.CreateTextNode({json.dumps(body)})) | Out-Null;"
        "$n = [Windows.UI.Notifications.ToastNotification]::new($x);"
        "[Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier('Windows PowerShell').Show($n)"
    )
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, timeout=60)


def main() -> int:
    now = dt.datetime.now()
    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    seen: dict = state.get("store", {})
    prods = products()
    apps = json.loads(APPS.read_text(encoding="utf-8")).get("programs", [])
    for a in apps:  # programs on the site with a Store link but no ID in RELEASES.md
        m = STORE_ID.search(a.get("store", "") or "")
        if m and not any(p.get("id") == m.group(0) for p in prods.values()):
            prods[a["name"]] = {"name": a["name"], "id": m.group(0), "version": "", "submitted": "", "status": "Live"}

    went_live, updated, waiting, problems, live = [], [], [], [], 0
    for p in sorted(prods.values(), key=lambda x: x["name"].lower()):
        sid = p.get("id")
        if not sid:
            continue
        st = p["status"].lower()
        if not (st.startswith("in certification") or st.startswith("live") or st.startswith("prepared")):
            continue
        state_now, last = store_page(sid)
        before = seen.get(sid)
        if state_now.startswith("error"):
            problems.append(f"{p['name']} ({sid}): Store page {state_now}")
            continue
        if state_now == "live":
            live += 1
            sub = p["submitted"][:10] if re.match(r"\d{4}-\d\d-\d\d", p["submitted"]) else ""
            if st.startswith("in certification") and (not p.get("had_live") or (sub and last and last[:10] >= sub)):
                went_live.append(f"**{p['name']} {p['version']}** is on the Microsoft Store (Store listing updated {last[:10] if last else '?'}; RELEASES.md still says \"{p['status']}\") — go-live steps due")
            elif st.startswith("in certification"):
                waiting.append(f"{p['name']} {p['version']}: update in certification since {sub or '?'} (the Store still has the listing of {last[:10] if last else '?'})")
            elif st.startswith("prepared"):
                pass                      # a built package not submitted: nothing to see on the Store
            elif before and last and before.get("last") and before["last"] != last:
                updated.append(f"**{p['name']}**: Store listing updated {last[:10]} (was {before['last'][:10]}); RELEASES.md newest {p['version']} \"{p['status']}\"")
            seen[sid] = {"name": p["name"], "last": last, "checked": now.isoformat(timespec="minutes")}
        elif st.startswith("in certification"):
            days = ""
            try:
                days = f", {(now.date() - dt.date.fromisoformat(p['submitted'][:10])).days} days since {p['submitted'][:10]}"
            except ValueError:
                pass
            waiting.append(f"{p['name']} {p['version']}: not on the Store yet{days}")
        elif st.startswith("live"):
            problems.append(f"{p['name']} ({sid}): RELEASES.md says live but the Store page says product not found")

    for a in apps:
        code, _ = fetch(a["page"])
        if code != 200:
            problems.append(f"softwareplus.ai page {a['page']} answered {code}")

    changed = bool(went_live or updated or problems)
    lines = [f"## {now:%Y-%m-%d %H:%M} — {'CHANGES' if changed else 'no changes'}", ""]
    def sec(title, items):
        if items:
            lines.append(f"**{title}**")
            lines.extend(f"- {i}" for i in items)
            lines.append("")
    sec("Went live", went_live)
    sec("Updates live", updated)
    sec("Still in certification", waiting)
    sec("Problems", problems)
    lines.append(f"{live} products live on the Microsoft Store; {len(apps)} program pages checked on softwareplus.ai.")
    lines.append("")

    head = "# Morning status report\n\nWritten by `docs/status-report/status_report.py` (Windows Task Scheduler, 5 AM daily). Newest first; the last 30 runs.\n\n"
    old = REPORT.read_text(encoding="utf-8") if REPORT.exists() else ""
    runs = re.split(r"\n(?=## \d{4}-)", old.split("\n", 4)[-1] if old.startswith("# Morning") else "")
    runs = [r.strip() for r in runs if r.strip().startswith("## ")][:29]
    REPORT.write_text(head + "\n".join(lines) + ("\n" + "\n\n".join(runs) + "\n" if runs else ""), encoding="utf-8")
    STATE.write_text(json.dumps({"store": seen, "last_run": now.isoformat(timespec="minutes")}, indent=1), encoding="utf-8")

    print("\n".join(lines))
    if changed and "--no-toast" not in sys.argv:
        body = "; ".join([x.replace("**", "").split(" — ")[0] for x in went_live + updated][:3]) or f"{len(problems)} problem(s)"
        toast("SoftwarePlus status: changes", body + " — see docs\\STATUS-REPORT.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
