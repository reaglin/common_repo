#!/usr/bin/env python3
"""
Validate docs/resources.json for a PlusBook (W.19), optionally live-check every
URL and YouTube oEmbed entry, and deterministically render docs/RESOURCES.md.

Usage:
    python verify_resources.py <TargetRepoPath> [--check-links] [--render-md] [--json-path <path>] [--md-path <path>]
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import http.cookiejar
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

VALID_LEVELS = {"Elementary", "MiddleSchool", "HighSchool", "College"}
VALID_SCOPES = {"book", "module"}
VALID_COSTS = {"free", "freemium", "paid"}
VALID_VENDOR_ROLES = {"manufacturer", "edu-supplier", "distributor", "open-hardware"}

CATEGORY_ORDER = [
    "website",
    "youtube",
    "oer",
    "simulation",
    "book",
    "equipment",
    "standard",
    "software",
    "audio",
    "organization",
]

CATEGORY_LABELS = {
    "website": "Websites",
    "youtube": "YouTube Videos",
    "oer": "Open Textbooks & OER",
    "simulation": "Interactive Simulations & Online Tools",
    "book": "External Books",
    "equipment": "Equipment & Lab Apparatus",
    "standard": "Standards, Datasheets & Official Manuals",
    "software": "Free Software, Libraries & Public Datasets",
    "audio": "Podcasts, Audio Lectures & Documentaries",
    "organization": "Professional Societies & Career Guides",
}

BLOCKED_BOOK_DOMAINS = {
    "amazon.com",
    "amazon.co.uk",
    "amazon.ca",
    "amzn.to",
    "a.co",
    "barnesandnoble.com",
    "chegg.com",
    "ebay.com",
    "walmart.com",
    "target.com",
    "bookshop.org",
    "abebooks.com",
    "thriftbooks.com",
    "goodreads.com",
    "alibris.com",
    "vitalsource.com",
    "redshelf.com",
}

TRACKING_PARAMS = {"si", "feature", "fbclid", "gclid", "mc_cid", "mc_eid"}

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36"
)


def parse_frontmatter(md_path: Path) -> dict[str, str]:
    """Extract top-level scalar YAML frontmatter keys without external dependencies."""
    text = md_path.read_text(encoding="utf-8-sig")
    if not text.startswith("---"):
        return {}
    lines = text.splitlines()
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return {}
    data: dict[str, str] = {}
    for line in lines[1:end_idx]:
        if not line or line[0].isspace() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            continue
        key, raw_val = line.split(":", 1)
        val = raw_val.strip()
        if not val:
            continue
        if (val.startswith('"') and val.endswith('"')) or (
            val.startswith("'") and val.endswith("'")
        ):
            val = val[1:-1]
        data[key.strip()] = val
    return data


def discover_book_content(repo_path: Path) -> dict[str, Any]:
    """Read manifest.json, module metadata, and item metadata from content/<book>/."""
    content_dir = repo_path / "content"
    if not content_dir.is_dir():
        return {"found": False, "modules": {}, "module_order": [], "items": {}}

    manifests = sorted(content_dir.glob("*/manifest.json"))
    if not manifests:
        return {"found": False, "modules": {}, "module_order": [], "items": {}}

    manifest_path = manifests[0]
    book_root = manifest_path.parent
    manifest = json.loads(manifest_path.read_text(encoding="utf-8-sig"))

    modules: dict[str, dict[str, Any]] = {}
    module_order: list[str] = []
    items: dict[str, dict[str, Any]] = {}

    for rel_mod in manifest.get("modules", []):
        mod_dir = book_root / rel_mod
        mod_md = mod_dir / "module.md"
        if not mod_md.is_file():
            continue
        fm = parse_frontmatter(mod_md)
        mod_id = fm.get("id", "").strip()
        if not mod_id:
            continue
        mod_info = {
            "id": mod_id,
            "number": fm.get("number", ""),
            "title": fm.get("title", mod_dir.name),
            "part": fm.get("part", ""),
            "folder": rel_mod,
            "items": [],
        }
        modules[mod_id] = mod_info
        module_order.append(mod_id)

        for item_file in sorted(mod_dir.glob("*.md")):
            if item_file.name.lower() == "module.md":
                continue
            item_fm = parse_frontmatter(item_file)
            item_id = item_fm.get("id", "").strip()
            if not item_id:
                continue
            item_info = {
                "id": item_id,
                "number": item_fm.get("number", ""),
                "title": item_fm.get("title", item_file.stem),
                "module": mod_id,
                "file": item_file.name,
            }
            items[item_id] = item_info
            mod_info["items"].append(item_id)

    return {
        "found": True,
        "manifest_path": manifest_path,
        "manifest": manifest,
        "modules": modules,
        "module_order": module_order,
        "items": items,
    }


def is_valid_iso_date(val: Any) -> bool:
    if not isinstance(val, str) or not re.match(r"^\d{4}-\d{2}-\d{2}$", val):
        return False
    try:
        datetime.date.fromisoformat(val)
        return True
    except ValueError:
        return False


def is_valid_isbn13(raw: Any) -> bool:
    if not isinstance(raw, str):
        return False
    digits = re.sub(r"[\s-]", "", raw)
    if not re.match(r"^(978|979)\d{10}$", digits):
        return False
    total = sum(int(ch) * (1 if i % 2 == 0 else 3) for i, ch in enumerate(digits[:12]))
    check = (10 - (total % 10)) % 10
    return check == int(digits[12])


def host_matches_blocked(url: str) -> str | None:
    parsed = urllib.parse.urlparse(url)
    host = (parsed.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    for blocked in BLOCKED_BOOK_DOMAINS:
        if host == blocked or host.endswith("." + blocked):
            return blocked
    return None


def find_tracking_params(url: str) -> list[str]:
    parsed = urllib.parse.urlparse(url)
    qs = urllib.parse.parse_qs(parsed.query, keep_blank_values=True)
    bad = []
    for k in qs:
        kl = k.lower()
        if kl.startswith("utm_") or kl in TRACKING_PARAMS:
            bad.append(k)
    return bad


def validate_url_syntax(url: Any, label: str, errors: list[str], warnings: list[str]) -> bool:
    if not isinstance(url, str) or not url.strip():
        errors.append(f"{label}: URL is missing or empty.")
        return False
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        errors.append(f"{label}: Invalid URL '{url}' (must be http/https with host).")
        return False
    if parsed.scheme == "http":
        warnings.append(f"{label}: Uses http:// instead of https:// ({url}).")
    tracking = find_tracking_params(url)
    if tracking:
        errors.append(
            f"{label}: URL contains tracking query parameter(s) {tracking}: {url}"
        )
    return True


def is_canonical_youtube_url(url: str) -> bool:
    parsed = urllib.parse.urlparse(url)
    host = (parsed.hostname or "").lower()
    if host not in {"www.youtube.com", "youtube.com"}:
        return False
    qs = urllib.parse.parse_qs(parsed.query)
    if parsed.path == "/watch" and "v" in qs and re.match(r"^[A-Za-z0-9_-]{11}$", qs["v"][0]):
        return True
    if parsed.path == "/playlist" and "list" in qs and len(qs["list"][0]) >= 10:
        return True
    return False


def parse_established_year(val: Any) -> int | None:
    if isinstance(val, int):
        return val
    if isinstance(val, str):
        m = re.search(r"(19|20)\d{2}", val)
        if m:
            return int(m.group(0))
    return None


def check_http_url(url: str, timeout: float = 12.0) -> tuple[str, int | None, str]:
    """Return (status_kind, http_code, detail) where status_kind in {'ok', 'warn', 'error'}."""
    headers = {"User-Agent": USER_AGENT, "Accept": "text/html,application/json,*/*;q=0.8"}
    opener = urllib.request.build_opener(
        urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())
    )

    def _attempt(method: str) -> tuple[str, int | None, str]:
        req = urllib.request.Request(url, headers=headers, method=method)
        try:
            with opener.open(req, timeout=timeout) as resp:
                code = resp.getcode()
                if method == "GET":
                    resp.read(256)
                if 200 <= code < 400:
                    return ("ok", code, f"HTTP {code}")
                return ("error", code, f"HTTP {code}")
        except urllib.error.HTTPError as e:
            code = e.code
            if code in {403, 429}:
                return ("warn", code, f"HTTP {code} (possible bot/WAF block)")
            return ("error", code, f"HTTP {code} {e.reason}")
        except Exception as e:
            return ("error", None, str(e))

    kind, code, detail = _attempt("HEAD")
    if kind == "ok":
        return (kind, code, detail)
    if code in {400, 403, 404, 405, 406, 500, 501} or code is None:
        kind, code, detail = _attempt("GET")
        if kind == "error" and code is None:
            kind, code, detail = _attempt("GET")
    return (kind, code, detail)


def check_youtube_oembed(url: str, timeout: float = 12.0) -> tuple[bool, dict[str, Any] | str]:
    oembed_url = (
        "https://www.youtube.com/oembed?format=json&url="
        + urllib.parse.quote(url, safe="")
    )
    req = urllib.request.Request(oembed_url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return (True, data)
    except urllib.error.HTTPError as e:
        return (False, f"YouTube oEmbed HTTP {e.code} ({e.reason})")
    except Exception as e:
        return (False, f"YouTube oEmbed failed: {e}")


def validate_resources(
    data: dict[str, Any],
    book: dict[str, Any],
    check_links: bool,
) -> tuple[list[str], list[str], dict[str, Any]]:
    errors: list[str] = []
    warnings: list[str] = []
    current_year = datetime.date.today().year

    for field in (
        "schemaVersion",
        "madeBy",
        "bookId",
        "bookTitle",
        "educationLevel",
        "lastVerified",
        "resources",
    ):
        if field not in data:
            errors.append(f"Top-level required field '{field}' is missing.")

    if data.get("educationLevel") not in VALID_LEVELS:
        errors.append(
            f"Invalid educationLevel '{data.get('educationLevel')}'; expected one of {sorted(VALID_LEVELS)}."
        )
    if not is_valid_iso_date(data.get("lastVerified")):
        errors.append(
            f"Invalid top-level lastVerified '{data.get('lastVerified')}' (expected YYYY-MM-DD)."
        )
    if book.get("found"):
        manifest_id = book["manifest"].get("id")
        if manifest_id and data.get("bookId") != manifest_id:
            warnings.append(
                f"bookId '{data.get('bookId')}' differs from manifest.json id '{manifest_id}'."
            )

    resources = data.get("resources")
    if not isinstance(resources, list):
        errors.append("Top-level 'resources' must be a JSON array.")
        return errors, warnings, {}

    seen_ids: set[str] = set()
    urls_to_check: dict[str, list[dict[str, Any]]] = defaultdict(list)
    youtube_entries: list[dict[str, Any]] = []
    per_module_counts: Counter[str] = Counter()

    valid_modules = book.get("modules", {})
    valid_items = book.get("items", {})

    for idx, res in enumerate(resources):
        if not isinstance(res, dict):
            errors.append(f"resources[{idx}] must be an object.")
            continue
        rid = res.get("id", f"<index {idx}>")
        label = f"[{rid}]"

        # ID checks
        if not isinstance(res.get("id"), str) or not re.match(
            r"^[a-z0-9][a-z0-9_-]*$", res["id"]
        ):
            errors.append(
                f"{label}: 'id' must be a lowercase slug matching ^[a-z0-9][a-z0-9_-]*$."
            )
        elif res["id"] in seen_ids:
            errors.append(f"{label}: Duplicate resource id '{res['id']}'.")
        else:
            seen_ids.add(res["id"])

        cat = res.get("category")
        if cat not in CATEGORY_LABELS:
            errors.append(
                f"{label}: Invalid category '{cat}'; expected one of {CATEGORY_ORDER}."
            )

        scope = res.get("scope")
        if scope not in VALID_SCOPES:
            errors.append(f"{label}: Invalid scope '{scope}'; expected 'book' or 'module'.")

        mods = res.get("modules")
        if not isinstance(mods, list):
            errors.append(f"{label}: 'modules' must be an array.")
            mods = []
        if scope == "book" and mods:
            errors.append(f"{label}: scope='book' must have empty 'modules' array.")
        if scope == "module" and not mods:
            errors.append(f"{label}: scope='module' must list at least one module ID.")
        for m in mods:
            per_module_counts[m] += 1
            if book.get("found") and m not in valid_modules:
                errors.append(f"{label}: Unknown module ID '{m}' (not in manifest modules).")

        item_ids = res.get("items", [])
        if item_ids is None:
            item_ids = []
        if not isinstance(item_ids, list):
            errors.append(f"{label}: 'items' must be an array when provided.")
            item_ids = []
        for it in item_ids:
            if book.get("found"):
                if it not in valid_items:
                    errors.append(f"{label}: Unknown item ID '{it}' (not found in content/).")
                elif scope == "module" and valid_items[it]["module"] not in mods:
                    warnings.append(
                        f"{label}: Item '{it}' belongs to module '{valid_items[it]['module']}', which is not in modules={mods}."
                    )

        title = res.get("title")
        if not isinstance(title, str) or len(title.strip()) < 3:
            errors.append(f"{label}: 'title' is required (min 3 characters).")

        summary = res.get("summary")
        if not isinstance(summary, str) or len(summary.strip()) < 30:
            errors.append(
                f"{label}: 'summary' is required and should be a substantive description (min 30 chars)."
            )

        if res.get("cost") not in VALID_COSTS:
            errors.append(
                f"{label}: Invalid cost '{res.get('cost')}'; expected one of {sorted(VALID_COSTS)}."
            )

        if not is_valid_iso_date(res.get("verifiedDate")):
            errors.append(
                f"{label}: Invalid verifiedDate '{res.get('verifiedDate')}' (expected YYYY-MM-DD)."
            )

        # Category-specific rules
        if cat == "youtube":
            if not isinstance(res.get("channel"), str) or not res["channel"].strip():
                errors.append(f"{label}: youtube resource requires 'channel'.")
            est_year = parse_established_year(res.get("channelEstablished"))
            if est_year is None:
                errors.append(
                    f"{label}: youtube resource requires 'channelEstablished' (year, e.g. '2012')."
                )
            elif est_year > current_year - 2:
                errors.append(
                    f"{label}: youtube channelEstablished ({est_year}) does not meet 2+ year requirement (must be <= {current_year - 2})."
                )
            url = res.get("url")
            if validate_url_syntax(url, label, errors, warnings):
                if not is_canonical_youtube_url(url):
                    errors.append(
                        f"{label}: youtube URL must be canonical https://www.youtube.com/watch?v=<11-char-id> or /playlist?list=<id> (got '{url}')."
                    )
                else:
                    youtube_entries.append(res)
                    urls_to_check[url].append(
                        {"label": label, "note": res.get("verificationNote")}
                    )

        elif cat == "book":
            authors = res.get("authors")
            if (
                not isinstance(authors, list)
                or not authors
                or not all(isinstance(a, str) and a.strip() for a in authors)
            ):
                errors.append(f"{label}: book resource requires non-empty 'authors' string list.")
            if not isinstance(res.get("publisher"), str) or not res["publisher"].strip():
                errors.append(f"{label}: book resource requires 'publisher'.")
            year = res.get("year")
            if not isinstance(year, int) or year < 1800 or year > current_year + 1:
                errors.append(f"{label}: book resource requires valid integer 'year'.")
            if not is_valid_isbn13(res.get("isbn13")):
                errors.append(
                    f"{label}: book resource requires valid 13-digit 'isbn13' with valid check digit (got '{res.get('isbn13')}')."
                )
            book_url = res.get("url")
            if book_url is not None and book_url != "":
                if validate_url_syntax(book_url, label, errors, warnings):
                    blocked = host_matches_blocked(book_url)
                    if blocked:
                        errors.append(
                            f"{label}: book URL points to blocked retailer/bookstore domain '{blocked}' ({book_url}). Use official book/publisher/author site only, or omit url."
                        )
                    else:
                        urls_to_check[book_url].append(
                            {"label": label, "note": res.get("verificationNote")}
                        )

        elif cat == "equipment":
            if not isinstance(res.get("equipmentType"), str) or not res["equipmentType"].strip():
                errors.append(f"{label}: equipment resource requires 'equipmentType'.")
            eq_url = res.get("url")
            vendors = res.get("vendors", [])
            if vendors is None:
                vendors = []
            if not isinstance(vendors, list):
                errors.append(f"{label}: equipment 'vendors' must be an array.")
                vendors = []
            if not eq_url and not vendors:
                errors.append(
                    f"{label}: equipment resource must provide 'url' and/or at least one vendor in 'vendors'."
                )
            if eq_url:
                if validate_url_syntax(eq_url, label, errors, warnings):
                    urls_to_check[eq_url].append(
                        {"label": label, "note": res.get("verificationNote")}
                    )
            for v_idx, v in enumerate(vendors):
                v_label = f"{label}.vendors[{v_idx}]"
                if not isinstance(v, dict):
                    errors.append(f"{v_label}: vendor entry must be an object.")
                    continue
                if not isinstance(v.get("name"), str) or not v["name"].strip():
                    errors.append(f"{v_label}: vendor requires 'name'.")
                if v.get("role") not in VALID_VENDOR_ROLES:
                    errors.append(
                        f"{v_label}: invalid vendor role '{v.get('role')}'; expected one of {sorted(VALID_VENDOR_ROLES)}."
                    )
                v_url = v.get("url")
                if validate_url_syntax(v_url, v_label, errors, warnings):
                    urls_to_check[v_url].append(
                        {"label": v_label, "note": res.get("verificationNote")}
                    )

        elif cat in CATEGORY_LABELS:
            if not isinstance(res.get("publisher"), str) or not res["publisher"].strip():
                errors.append(f"{label}: '{cat}' resource requires 'publisher'.")
            url = res.get("url")
            if validate_url_syntax(url, label, errors, warnings):
                urls_to_check[url].append(
                    {"label": label, "note": res.get("verificationNote")}
                )

    # Density guidance checks (warning only)
    for mod_id, count in sorted(per_module_counts.items()):
        if count < 4:
            warnings.append(
                f"Module '{mod_id}' has {count} resources (recommended target: 4–10)."
            )
        elif count > 10:
            warnings.append(
                f"Module '{mod_id}' has {count} resources (recommended target: 4–10; consider trimming weaker links)."
            )

    # Live HTTP & YouTube oEmbed checks
    link_stats = {"checked": 0, "ok": 0, "warn": 0, "error": 0, "youtube_checked": 0}
    if check_links:
        unique_urls = list(urls_to_check.keys())
        link_stats["checked"] = len(unique_urls)
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
            http_futures = {pool.submit(check_http_url, u): u for u in unique_urls}
            for fut in concurrent.futures.as_completed(http_futures):
                u = http_futures[fut]
                kind, _code, detail = fut.result()
                refs = urls_to_check[u]
                if kind == "ok":
                    link_stats["ok"] += 1
                elif kind == "warn":
                    link_stats["warn"] += 1
                    labels_without_note = [r["label"] for r in refs if not r.get("note")]
                    if labels_without_note:
                        warnings.append(
                            f"WAF/bot check on {u} ({detail}) for {', '.join(labels_without_note)} — verify manually and add 'verificationNote'."
                        )
                else:
                    link_stats["error"] += 1
                    labels = ", ".join(r["label"] for r in refs)
                    errors.append(f"Broken link ({detail}) for {labels}: {u}")

            yt_futures = {
                pool.submit(check_youtube_oembed, r["url"]): r for r in youtube_entries
            }
            link_stats["youtube_checked"] = len(youtube_entries)
            for fut in concurrent.futures.as_completed(yt_futures):
                r = yt_futures[fut]
                ok, payload = fut.result()
                label = f"[{r['id']}]"
                if not ok:
                    errors.append(f"{label}: {payload} ({r['url']})")
                elif isinstance(payload, dict):
                    actual_channel = str(payload.get("author_name", "")).strip()
                    listed_channel = str(r.get("channel", "")).strip()
                    if (
                        actual_channel
                        and listed_channel
                        and listed_channel.lower() not in actual_channel.lower()
                        and actual_channel.lower() not in listed_channel.lower()
                    ):
                        errors.append(
                            f"{label}: YouTube channel mismatch — listed '{listed_channel}', YouTube oEmbed reports '{actual_channel}'."
                        )

    return errors, warnings, {"per_module_counts": per_module_counts, "link_stats": link_stats}


def format_resource_md(res: dict[str, Any]) -> list[str]:
    """Render one resource entry as clean Markdown bullet block."""
    cat = res["category"]
    title = res["title"]
    url = res.get("url")
    cost = res.get("cost", "free")
    cost_badge = {"free": "Free", "freemium": "Freemium", "paid": "Paid"}.get(cost, cost)

    header_title = f"[{title}]({url})" if url else f"**{title}**"
    if url:
        header_title = f"**[{title}]({url})**"

    meta_parts: list[str] = []
    if cat == "youtube":
        ch = res.get("channel", "")
        est = res.get("channelEstablished", "")
        dur = res.get("duration", "")
        ch_str = f"Channel: {ch}" + (f" (est. {est})" if est else "")
        meta_parts.append(ch_str)
        if dur:
            meta_parts.append(f"Duration: {dur}")
    elif cat == "book":
        authors = ", ".join(res.get("authors", []))
        pub = res.get("publisher", "")
        year = res.get("year", "")
        ed = res.get("edition", "")
        isbn = res.get("isbn13", "")
        if authors:
            meta_parts.append(f"Author(s): {authors}")
        pub_str = f"{pub} ({year})" if year else pub
        if ed:
            pub_str += f", {ed}"
        if pub_str:
            meta_parts.append(f"Publisher: {pub_str}")
        if isbn:
            meta_parts.append(f"ISBN-13: `{isbn}`")
    elif cat == "equipment":
        eq_type = res.get("equipmentType", "")
        used_in = res.get("usedIn", "")
        if eq_type:
            meta_parts.append(f"Type: {eq_type}")
        if used_in:
            meta_parts.append(f"Used in: {used_in}")
    else:
        pub = res.get("publisher", "")
        if pub:
            meta_parts.append(f"Publisher: {pub}")
        if res.get("standardCode"):
            meta_parts.append(f"Code: `{res['standardCode']}`")
        if res.get("format"):
            meta_parts.append(f"Format: {res['format']}")
        if res.get("license"):
            meta_parts.append(f"License: {res['license']}")

    meta_parts.append(f"Cost: {cost_badge}")
    items = res.get("items") or []
    if items:
        meta_parts.append("Items: " + ", ".join(f"`{i}`" for i in items))

    lines = [
        f"- {header_title} (`{res['id']}`)",
        f"  - *{' · '.join(meta_parts)}*",
        f"  - {res['summary'].strip()}",
    ]

    if cat == "equipment" and res.get("vendors"):
        vendor_links = [
            f"[{v['name']}]({v['url']}) ({v['role']})" for v in res["vendors"]
        ]
        lines.append(f"  - **Vendors / Info:** {', '.join(vendor_links)}")

    if res.get("levelNotes"):
        lines.append(f"  - *Level note:* {res['levelNotes']}")
    if res.get("verificationNote"):
        lines.append(f"  - *Verification note:* {res['verificationNote']}")

    return lines


def render_markdown(data: dict[str, Any], book: dict[str, Any]) -> str:
    resources: list[dict[str, Any]] = data.get("resources", [])
    book_resources = [r for r in resources if r.get("scope") == "book"]
    by_module: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in resources:
        if r.get("scope") == "module":
            for m in r.get("modules", []):
                by_module[m].append(r)

    cat_counts = Counter(r.get("category") for r in resources)

    lines: list[str] = [
        f"# External Resources — {data.get('bookTitle', data.get('bookId', 'PlusBook'))}",
        "",
        f"> **Generated for PlusBook Resources Tab (`W.19`)** from `docs/resources.json` by `verify_resources.py --render-md`.",
        f"> **Book ID:** `{data.get('bookId', '')}` · **Education Level:** `{data.get('educationLevel', '')}` · **Last Verified:** `{data.get('lastVerified', '')}` · **Total Resources:** {len(resources)}",
        "",
    ]
    if data.get("notes"):
        lines.extend([data["notes"].strip(), ""])

    # Category summary
    lines.extend([
        "## Summary by Category",
        "",
        "| Category | Count |",
        "|---|---:|",
    ])
    for cat in CATEGORY_ORDER:
        if cat_counts[cat]:
            lines.append(f"| {CATEGORY_LABELS[cat]} (`{cat}`) | {cat_counts[cat]} |")
    lines.extend([f"| **Total** | **{len(resources)}** |", ""])

    # Per-module coverage table
    module_order = book.get("module_order", []) if book.get("found") else []
    known_mods = book.get("modules", {}) if book.get("found") else {}
    ordered_mod_ids = list(module_order) + [m for m in sorted(by_module) if m not in module_order]

    lines.extend([
        "## Module Coverage",
        "",
        "| Module | ID | Title | Resources | Categories |",
        "|---|---|---|---:|---|",
    ])
    for mid in ordered_mod_ids:
        mod_res = by_module.get(mid, [])
        if not mod_res and mid in known_mods and str(known_mods[mid].get("number", "")) == "0":
            continue
        info = known_mods.get(mid, {})
        num = info.get("number", "—")
        title = info.get("title", mid)
        cats_present = ", ".join(
            sorted({r["category"] for r in mod_res}, key=lambda c: CATEGORY_ORDER.index(c) if c in CATEGORY_ORDER else 99)
        ) or "*Not yet researched*"
        lines.append(f"| M{num} | `{mid}` | {title} | {len(mod_res)} | {cats_present} |")
    lines.append("")

    # Whole-book essentials
    lines.extend(["## Whole-Book Essentials", ""])
    if not book_resources:
        lines.extend(["*No whole-book resources recorded yet.*", ""])
    else:
        for cat in CATEGORY_ORDER:
            cat_items = [r for r in book_resources if r.get("category") == cat]
            if not cat_items:
                continue
            lines.extend([f"### {CATEGORY_LABELS[cat]}", ""])
            for r in cat_items:
                lines.extend(format_resource_md(r))
            lines.append("")

    # Per-module sections
    lines.extend(["## Resources by Module", ""])
    for mid in ordered_mod_ids:
        mod_res = by_module.get(mid, [])
        if not mod_res:
            continue
        info = known_mods.get(mid, {})
        num = info.get("number", "")
        title = info.get("title", mid)
        heading = f"### Module {num}: {title} (`{mid}`)" if num != "" else f"### {title} (`{mid}`)"
        lines.extend([heading, ""])
        if info.get("part"):
            lines.extend([f"*{info['part']}*", ""])
        for cat in CATEGORY_ORDER:
            cat_items = [r for r in mod_res if r.get("category") == cat]
            if not cat_items:
                continue
            lines.extend([f"#### {CATEGORY_LABELS[cat]}", ""])
            for r in cat_items:
                lines.extend(format_resource_md(r))
            lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate PlusBook docs/resources.json (W.19), check links, and render docs/RESOURCES.md."
    )
    parser.add_argument("repo", type=Path, help="Path to the target PlusBook repository.")
    parser.add_argument(
        "--json-path",
        type=Path,
        default=None,
        help="Override path to resources.json (default: <repo>/docs/resources.json).",
    )
    parser.add_argument(
        "--md-path",
        type=Path,
        default=None,
        help="Override path to RESOURCES.md (default: <repo>/docs/RESOURCES.md).",
    )
    parser.add_argument(
        "--check-links",
        action="store_true",
        help="Live-verify all HTTP/HTTPS URLs and YouTube oEmbed metadata.",
    )
    parser.add_argument(
        "--render-md",
        action="store_true",
        help="Deterministically render docs/RESOURCES.md from docs/resources.json.",
    )
    args = parser.parse_args()

    repo_path = args.repo.resolve()
    json_path = args.json_path.resolve() if args.json_path else repo_path / "docs" / "resources.json"
    md_path = args.md_path.resolve() if args.md_path else repo_path / "docs" / "RESOURCES.md"

    if not json_path.is_file():
        print(f"ERROR: Could not find {json_path}", file=sys.stderr)
        return 2

    try:
        data = json.loads(json_path.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as e:
        print(f"ERROR: Invalid JSON in {json_path}: {e}", file=sys.stderr)
        return 2

    book = discover_book_content(repo_path)
    if not book.get("found"):
        print(f"WARNING: No content/<book>/manifest.json found under {repo_path}; skipping module/item ID cross-checks.")

    errors, warnings, stats = validate_resources(data, book, check_links=args.check_links)

    if args.render_md and not errors:
        md_path.parent.mkdir(parents=True, exist_ok=True)
        md_content = render_markdown(data, book)
        md_path.write_text(md_content, encoding="utf-8")
        print(f"Rendered {md_path} ({len(data.get('resources', []))} resources).")
    elif args.render_md and errors:
        print("Skipped rendering RESOURCES.md because validation errors were found.")

    print(
        f"Summary: {len(data.get('resources', []))} resources, "
        f"{len(errors)} error(s), {len(warnings)} warning(s)."
    )
    if args.check_links and stats.get("link_stats"):
        ls = stats["link_stats"]
        print(
            f"Links: {ls['checked']} checked ({ls['ok']} ok, {ls['warn']} WAF/warn, {ls['error']} broken), "
            f"{ls['youtube_checked']} YouTube oEmbed checked."
        )

    for w in warnings:
        print(f"WARN:  {w}")
    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
