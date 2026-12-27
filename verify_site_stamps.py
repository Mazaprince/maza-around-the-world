#!/usr/bin/env python3
"""Daily full-site verification pass for the "آخر تحديث" stamp (Mohamed 2026-12-26).

Stamp semantics: the date on a page means "we CHECKED this page on this date
and its information is current" — not only "its content changed that day".
page_dates.json therefore keeps two dates per page:
  "d" = last content-change date (managed by build.py via body hash)
  "v" = last VERIFIED date (managed ONLY by this script)
Displayed stamp (build.py) = max(d, v).

What this pass does, honestly:
  1. Builds the URL list = union of sitemap.xml <loc> paths and page_dates.json
     keys (every built page).
  2. Fetches EVERY page live from https://www.mazaaroundtheworld.com and checks:
       - HTTP 200
       - the page renders a stamp (class="page-updated")
       - no char-by-char <li> bug (>= 20 list items whose text is <= 3 chars,
         the same threshold as the 2026-12-26 dvfix sweep)
  3. Pages that PASS get "v" = today (America/New_York) in page_dates.json.
     Pages that FAIL do NOT get stamped; they are listed in the report and
     printed as FAIL lines so the daily audit reports them as problems.
  4. Writes a JSON report next to this script's --report path.

Daily all-80 audit flow: run this script -> python3 build.py -> push changed
files (build.py + page_dates.json are source files; the rebuilt HTML carries
the new stamps).

Usage: python3 verify_site_stamps.py [--report PATH] [--workers N] [--dry-run]
Exit code: 0 if every page passed, 2 if any page failed.
"""
import concurrent.futures as cf
import datetime as dt
import html as html_mod
import json
import os
import re
import sys
import threading
import time
from zoneinfo import ZoneInfo

import requests

_tls = threading.local()


def _session():
    s = getattr(_tls, "s", None)
    if s is None:
        s = requests.Session()
        s.headers.update({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                                      "Chrome/120.0 Safari/537.36 MazaSiteVerify/1.0"})
        _tls.s = s
    return s

ROOT = os.path.dirname(os.path.abspath(__file__))
DOMAIN = "https://www.mazaaroundtheworld.com"
PAGE_DATES_FILE = os.path.join(ROOT, "page_dates.json")
SITEMAP_FILE = os.path.join(ROOT, "sitemap.xml")
SHORT_LI_LIMIT = 20  # >= this many tiny <li> items = char-by-char bug
LI_RE = re.compile(r"<li[^>]*>(.*?)</li>", re.S | re.I)
TAG_RE = re.compile(r"<[^>]+>")


def page_paths():
    paths = set()
    try:
        sm = open(SITEMAP_FILE, encoding="utf-8").read()
        for loc in re.findall(r"<loc>(.*?)</loc>", sm):
            p = loc.replace(DOMAIN, "").strip()
            paths.add(p if p else "/")
    except Exception:
        pass
    try:
        pd = json.load(open(PAGE_DATES_FILE, encoding="utf-8"))
        paths.update(pd.keys())
    except Exception:
        pass
    return sorted(paths)


def check(path):
    url = DOMAIN + path
    status, body, err = None, "", None
    for attempt in range(3):  # Cloudflare resets bursts; retry gently
        try:
            r = _session().get(url, timeout=25)
            status, body = r.status_code, r.text
            err = None
            break
        except Exception as e:
            err = e
            time.sleep(2 * (attempt + 1))
    if err is not None:
        return path, False, f"fetch error: {err}"
    if status != 200:
        return path, False, f"HTTP {status}"
    if 'class="page-updated"' not in body:
        return path, False, "stamp missing (no page-updated element)"
    short = 0
    for item in LI_RE.findall(body):
        text = html_mod.unescape(TAG_RE.sub("", item)).strip()
        if len(text) <= 3:
            short += 1
    if short >= SHORT_LI_LIMIT:
        return path, False, f"char-bug pattern: {short} tiny <li> items"
    return path, True, "ok"


def main():
    args = sys.argv[1:]
    report = os.path.join(ROOT, "stamp-verification-latest.json")
    workers = 6
    dry = "--dry-run" in args
    if "--report" in args:
        report = args[args.index("--report") + 1]
    if "--workers" in args:
        workers = int(args[args.index("--workers") + 1])
    today = dt.datetime.now(ZoneInfo("America/New_York")).date().isoformat()

    paths = page_paths()
    print(f"Verifying {len(paths)} pages live for {today} ...", flush=True)
    passed, failures = [], []
    with cf.ThreadPoolExecutor(max_workers=workers) as ex:
        for path, ok, why in ex.map(check, paths):
            if ok:
                passed.append(path)
            else:
                failures.append({"path": path, "reason": why})
                print(f"FAIL {path}: {why}", flush=True)
    print(f"PASS {len(passed)} / {len(paths)}; FAIL {len(failures)}", flush=True)

    if not dry:
        pd = json.load(open(PAGE_DATES_FILE, encoding="utf-8"))
        changed = 0
        for p in passed:
            rec = pd.get(p)
            if rec is None:
                continue
            if rec.get("v") != today:
                rec["v"] = today
                changed += 1
        with open(PAGE_DATES_FILE, "w", encoding="utf-8") as f:
            json.dump(pd, f, ensure_ascii=False, sort_keys=True, indent=0)
        print(f"page_dates.json: last_verified={today} set on {changed} pages "
              f"(failures NOT stamped)", flush=True)

    rep = {"date": today, "total": len(paths), "passed": len(passed),
           "failed": len(failures), "failures": failures}
    with open(report, "w", encoding="utf-8") as f:
        json.dump(rep, f, ensure_ascii=False, indent=1)
    print(f"Report: {report}", flush=True)
    return 0 if not failures else 2


if __name__ == "__main__":
    sys.exit(main())
