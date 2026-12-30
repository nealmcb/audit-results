#!/usr/bin/env python3
"""Capture state audit pages repeatedly, keeping a timestamped, hashed copy each time they change.

Purpose (2026-11-10): to show what each state had published before its audit's random seed was
drawn, we need copies of the relevant pages captured before the draw, with times. This fetches
every URL in watchlist.json, stores a new copy under captures/<slug>/ only when its content
changes (for HTML, its visible text, since many sites embed random IDs in their markup), and appends one line per fetch to captures/log.jsonl (UTC time, slug, URL, HTTP status,
sha256, bytes, whether it changed, and "blocked" when a bot challenge or 403 was returned).
Blocked URLs need a browser save, archive.ph, or a Cowork/Grok/Gemini prompt instead.

Committing captures/log.jsonl to the public repo after each round gives an independent,
timestamped record (git history plus GitHub's push time) of what was seen when.

Usage:
    python3 -I scripts/capture.py [--watchlist watchlist.json] [--out captures]
    python3 -I scripts/capture.py --loop 1800 --until 2026-11-22T00:00Z   # adaptive, from every 30 min

With --loop, pages are fetched on an adaptive schedule (see interval_for): unchanged pages back off
to every 12 hours, pages that always refuse to once a day, and "hot_until" in a watchlist entry keeps
a page at the base interval through an event. Requests are conditional (ETag, Last-Modified) where
the server supports it, and a 304 Not Modified is logged as unchanged. "dated_list": true in a
watchlist entry ignores the order of same-day items in a list of dated releases.
"""
import argparse
import datetime
import hashlib
import html
import html.parser
import json
import os
import pathlib
import re
import subprocess
import tempfile
import sys
import time
import urllib.parse

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"


def utcnow():
    return datetime.datetime.now(datetime.timezone.utc)


def fetch(url, etag=None, last_modified=None):
    """GET url, conditionally if we have its ETag or Last-Modified. Returns body (None on a 304
    or an error), status, content type, final URL, error, and the response's ETag and Last-Modified."""
    hdr = tempfile.NamedTemporaryFile(delete=False)
    hdr.close()
    argv = ["curl", "-sS", "-L", "--compressed", "--max-time", "90", "-A", UA, "-D", hdr.name,
            "-o", "-", "-w", "\n__META__%{http_code}\t%{content_type}\t%{url_effective}"]
    if etag:
        argv += ["-H", f"If-None-Match: {etag}"]
    if last_modified:
        argv += ["-H", f"If-Modified-Since: {last_modified}"]
    r = subprocess.run(argv + [url], capture_output=True)
    heads = pathlib.Path(hdr.name).read_text(errors="replace")
    os.unlink(hdr.name)
    # the last response's headers (after redirects)
    block = heads.strip().split("\r\n\r\n")[-1]
    h = {k.strip().lower(): v.strip() for k, _, v in (l.partition(":") for l in block.splitlines()[1:]) if _}
    if r.returncode != 0:
        return None, None, None, None, r.stderr.decode(errors="replace").strip()[:200], None, None
    out = r.stdout
    i = out.rfind(b"\n__META__")
    body, meta = out[:i], out[i + 9:].decode(errors="replace")
    code, ctype, final = (meta.split("\t") + ["", "", ""])[:3]
    code = int(code or 0)
    return (None if code == 304 else body), code, ctype, final, None, h.get("etag"), h.get("last-modified")


# Adaptive schedule. The loop wakes every --loop seconds (the base interval); a page is fetched
# only when due. Each fetch that finds no change doubles its interval, up to MAX_INTERVAL; a change
# resets it to the base. A page that has refused every fetch drops to once a day. A watchlist entry's
# "hot_until" (UTC) keeps it at the base interval until then, e.g. through a seed draw.
MAX_INTERVAL = 12 * 3600
REFUSED_INTERVAL = 24 * 3600


def parse_time(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))


def interval_for(w, history, base, now):
    """Seconds between fetches for watchlist entry w, given its log records (oldest first)."""
    if w.get("hot_until") and now < parse_time(w["hot_until"]):
        return base
    ok = lambda r: r.get("status") in (304,) or (r.get("status") and 200 <= r["status"] < 300 and not r.get("blocked"))
    if len(history) >= 3 and not any(ok(r) for r in history):
        return REFUSED_INTERVAL
    quiet = 0
    for r in reversed(history):
        if r.get("file"):
            break
        quiet += 1
    return min(base * 2 ** quiet, MAX_INTERVAL)


def is_due(w, history, base, now):
    if not history:
        return True
    elapsed = (now - parse_time(history[-1]["time"])).total_seconds()
    return elapsed >= interval_for(w, history, base, now) - 120  # two minutes' slack for round timing


# Per-load noise seen in visible text: UUID-like IDs, cache-busting "digits-digits" tokens and
# clock times. Plain 20-digit numbers are deliberately NOT filtered: a seed appearing on a page is
# exactly the change we want to catch.
NOISE = [
    re.compile(r"\b[0-9a-z]{8}-[0-9a-z]{4}-[0-9a-z]{4}-[0-9a-z]{4}-[0-9a-z]{12}\b", re.I),
    re.compile(r"\b\d{15,}-\d{10,}\b"),
    re.compile(r"\b\d{1,2}:\d{2}:\d{2}\b"),
    # a date with a clock time, as on live results pages ("Updated 11/12/2026 04:30 PM", a county's
    # "11/12/26 12:03 PM"); dates alone, and seeds, still count as changes
    re.compile(r"\b\d{1,2}/\d{1,2}/\d{2,4} +\d{1,2}:\d{2}(?::\d{2})? *[AP]M\b", re.I),
    # South Carolina's live count of registered voters
    re.compile(r"\b\d{1,3}(?:,\d{3})+ Current number of registered voters", re.I),

]


# Text removed outright, not replaced by a marker, because it also moves around the page between loads.
REMOVE = [
    # a spam-trap form field (Gravity Forms "honeypot") whose label rotates between loads and which
    # sits at a different place in the form each time: "CAPTCHA Comments" on South Carolina's audit
    # page in November 2026, plain "Phone", "LinkedIn", "Company", "Instagram", "X/Twitter" from
    # December 7
    re.compile(r"(?:CAPTCHA )?[\w/-]+ This field is for validation purposes and should be left unchanged\."),
]


class _ChromeStripper(html.parser.HTMLParser):
    """Drops site navigation and page chrome: <nav>, <header>, <footer>, and any element whose id or
    class names a menu (e.g. Washington's <div id="off-canvas"> mobile menu). Site-wide menu edits
    then don't count as changes to an audit page."""
    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
    CHROME_TAGS = {"nav", "header", "footer"}
    # whole class or id names only: "off-canvas" is the menu, "off-canvas-wrapper" wraps the page
    CHROME_NAMES = {"off-canvas", "navbar", "menu", "main-menu", "mega-menu", "breadcrumb",
                    "breadcrumbs", "site-header", "site-footer", "global-nav", "skip-link"}

    def __init__(self):
        super().__init__(convert_charrefs=False)
        # while skipping, count only the tag that started the skip: other tags (an <li> or <p> whose
        # end tag HTML lets you omit) would unbalance a count of all tags and swallow the rest of the page
        self.out, self.skip_tag, self.skip = [], None, 0

    def handle_starttag(self, tag, attrs):
        if self.skip_tag:
            if tag == self.skip_tag:
                self.skip += 1
            return
        if tag in self.VOID:
            self.out.append(self.get_starttag_text() or "")
            return
        names = {n.lower() for k, v in attrs if k in ("id", "class") and v for n in v.split()}
        if tag in self.CHROME_TAGS or names & self.CHROME_NAMES:
            self.skip_tag, self.skip = tag, 1
            return
        self.out.append(self.get_starttag_text() or "")

    def handle_endtag(self, tag):
        if self.skip_tag:
            if tag == self.skip_tag:
                self.skip -= 1
                if self.skip == 0:
                    self.skip_tag = None
            return
        if tag not in self.VOID:
            self.out.append(f"</{tag}>")

    def handle_data(self, d):
        if not self.skip_tag:
            self.out.append(d)

    def handle_entityref(self, name):
        if not self.skip_tag:
            self.out.append(f"&{name};")

    def handle_charref(self, name):
        if not self.skip_tag:
            self.out.append(f"&#{name};")


def strip_chrome(s):
    p = _ChromeStripper()
    try:
        p.feed(s)
        p.close()
    except Exception:
        return s  # unparseable: hash the whole page rather than risk losing content
    return "".join(p.out)


DATED_ITEM = re.compile(r'(?is)<li>\s*<span class="date">\s*(\d{1,2})/(\d{1,2})/(\d{4})\s*</span>.*?</li>')


def settle_dated_list(s):
    """Put a list of dated items (press releases) in a fixed order, and drop those with the oldest
    date shown. Connecticut's server returns items that share a date in a different order on each
    load, so they shuffle, and the oldest ones swap on and off the end of the page (2026-12-29).
    New, reworded or withdrawn items with later dates still count as changes. Used for watchlist
    entries with "dated_list": true."""
    items = [((int(m[3]), int(m[1]), int(m[2])), m[0]) for m in DATED_ITEM.finditer(s)]
    if len({d for d, _ in items}) < 2:
        return s
    oldest = min(d for d, _ in items)
    return DATED_ITEM.sub(" ", s) + " ".join(t for d, t in sorted(items, reverse=True) if d > oldest)


def text_hash(body, ctype, dated_list=False):
    """Hash of the visible text for HTML pages (so random IDs in markup don't count as changes);
    the raw bytes for everything else. dated_list: see settle_dated_list."""
    if "html" not in (ctype or ""):
        return hashlib.sha256(body).hexdigest()
    s = body.decode("utf-8", errors="replace")
    s = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", s)
    s = strip_chrome(s)
    if dated_list:
        s = settle_dated_list(s)
    s = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
    for rx in NOISE:
        s = rx.sub("~", s)
    for rx in REMOVE:
        s = rx.sub(" ", s)
    return hashlib.sha256(s.encode()).hexdigest()


def ext_for(ctype, url):
    if "pdf" in (ctype or ""):
        return ".pdf"
    if "html" in (ctype or ""):
        return ".html"
    m = re.search(r"\.(xlsx?|csv|zip|json|txt|docx?)(?:$|\?)", url, re.I)
    return "." + m.group(1).lower() if m else ".bin"


# Bot-challenge pages served instead of the real page (sometimes with HTTP 200). They are not
# evidence, so they count as blocked and are never saved.
CHALLENGE_MARKERS = (b"challenges.cloudflare.com", b"cf-mitigated", b"Radware Captcha Page",
                     b"botmanager_support@radware.com", b"think that you are a bot",
                     b"Incapsula incident ID", b"_Incapsula_Resource")


def is_challenge_host(url):
    host = (urllib.parse.urlsplit(url).hostname or "").lower()
    return "radware" in host or "perfdrive" in host


def redact_url(url):
    """A challenge redirect's URL without its query, which is only session data."""
    u = urllib.parse.urlsplit(url)
    return f"{u.scheme}://{u.netloc}{u.path}"


def is_challenge(code, body, final_url=""):
    if code == 403:
        return True
    if final_url and is_challenge_host(final_url):
        return True
    head = body[:60000]
    return any(m in head for m in CHALLENGE_MARKERS)


LARGE_BYTES = 10_000_000          # captures larger than this are kept out of git
LARGE_DIR = "captures-large"      # gitignored; mirrors captures/<slug>/


def one_round(watch, out, base=None):
    """Fetch every watched page (or, with base, every page that is due under the schedule)."""
    log = out / "log.jsonl"
    last, history, validators, last_file = {}, {}, {}, {}
    if log.exists():
        for line in log.read_text().splitlines():
            r = json.loads(line)
            history.setdefault(r["slug"], []).append(r)
            if r.get("etag") or r.get("last_modified"):
                validators[r["slug"]] = (r.get("etag"), r.get("last_modified"))
            if r.get("file") and (out.parent / r["file"]).exists():
                last_file[r["slug"]] = (out.parent / r["file"], r.get("content_type") or "")
            elif r.get("text_sha256") and r["slug"] not in last_file:
                last[r["slug"]] = r["text_sha256"]
    # Compare against the last saved copy, re-hashed with the current text_hash, so a change in how
    # pages are hashed (e.g. ignoring navigation) doesn't make every page look changed once.
    dated = {w["slug"] for w in watch if w.get("dated_list")}
    for slug, (f, ctype) in last_file.items():
        last[slug] = text_hash(f.read_bytes(), ctype, slug in dated)
    with log.open("a") as lf:
        fetched = 0
        for w in watch:
            t = utcnow()
            if base and not is_due(w, history.get(w["slug"], []), base, t):
                continue
            fetched += 1
            # "conditional": false in the watchlist turns off If-None-Match/If-Modified-Since for
            # servers that answer 304 even when the page changed (seen on Colorado's Audit Center)
            etag, lastmod = validators.get(w["slug"], (None, None)) if w.get("conditional", True) else (None, None)
            body, code, ctype, final, err, new_etag, new_lastmod = fetch(w["url"], etag, lastmod)
            if final and is_challenge_host(final):
                final = redact_url(final)
            rec = {"time": t.isoformat(timespec="seconds").replace("+00:00", "Z"), "slug": w["slug"],
                   "state": w["state"], "url": w["url"], "status": code, "error": err}
            if new_etag or new_lastmod:
                rec.update(etag=new_etag, last_modified=new_lastmod)
            if code == 304:
                rec.update(changed=False, not_modified=True)
            if body is not None:
                blocked = is_challenge(code, body, final)
                sha = hashlib.sha256(body).hexdigest()
                tsha = text_hash(body, ctype, w["slug"] in dated)
                changed = tsha != last.get(w["slug"])
                rec.update(sha256=None if blocked else sha, text_sha256=None if blocked else tsha,
                           bytes=len(body), content_type=ctype,
                           final_url=final, blocked=blocked, changed=changed and not blocked)
                if changed and not blocked and code and 200 <= code < 300:
                    # Files over LARGE_BYTES go to a gitignored sibling folder, so one big file that
                    # keeps changing can't swell the repository; the log, which is committed and
                    # covered by every commitment, still records each copy's SHA-256 (2026-11-20).
                    big = len(body) > LARGE_BYTES
                    d = (out.parent / LARGE_DIR if big else out) / w["slug"]
                    d.mkdir(parents=True, exist_ok=True)
                    f = d / (t.strftime("%Y%m%dT%H%M%SZ") + ext_for(ctype, w["url"]))
                    f.write_bytes(body)
                    rec["file"] = str(f.relative_to(out.parent))
                    last[w["slug"]] = tsha
            lf.write(json.dumps(rec) + "\n")
            lf.flush()
            time.sleep(2)
    return fetched


def record_capture(out, slug, state, url, path, via, when=None, final_url=None):
    """Add a copy made outside the loop (a browser or Cowork capture, or a file fetched by hand) to
    captures/ and log.jsonl, the same way the loop records its own fetches.

    Added 2026-12-04 so pasted Cowork captures and hand-downloaded files are logged consistently.
    Files over LARGE_BYTES go to the gitignored captures-large/ folder; the log, which is committed,
    keeps their SHA-256 either way. Returns the log record.
    """
    body = pathlib.Path(path).read_bytes()
    t = when or utcnow()
    if isinstance(t, str):
        t = datetime.datetime.fromisoformat(t.replace("Z", "+00:00"))
    ext = pathlib.Path(path).suffix or ".txt"
    big = len(body) > LARGE_BYTES
    d = (out.parent / LARGE_DIR if big else out) / slug
    d.mkdir(parents=True, exist_ok=True)
    f = d / (t.strftime("%Y%m%dT%H%M%SZ") + "-browser" + ext)
    f.write_bytes(body)
    rec = {"time": t.isoformat(timespec="seconds").replace("+00:00", "Z"), "slug": slug, "state": state,
           "url": url, "status": 200, "error": None, "sha256": hashlib.sha256(body).hexdigest(),
           "bytes": len(body), "content_type": None, "final_url": final_url or url, "blocked": False,
           "changed": True, "file": str(f.relative_to(out.parent)), "via": via}
    with (out / "log.jsonl").open("a") as lf:
        lf.write(json.dumps(rec) + "\n")
    return rec


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "record":
        ap = argparse.ArgumentParser(description="record a capture made outside the loop")
        ap.add_argument("record")
        for opt in ("--slug", "--state", "--url", "--file", "--via"):
            ap.add_argument(opt, required=True)
        ap.add_argument("--time", help="UTC capture time, e.g. 2026-12-04T17:30:00Z (default now)")
        ap.add_argument("--final-url")
        ap.add_argument("--out", default="captures")
        a = ap.parse_args()
        rec = record_capture(pathlib.Path(a.out), a.slug, a.state, a.url, a.file, a.via, a.time, a.final_url)
        print(rec["file"], rec["sha256"])
        return
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--watchlist", default="watchlist.json")
    ap.add_argument("--out", default="captures")
    ap.add_argument("--loop", type=int, help="repeat every N seconds")
    ap.add_argument("--until", help="stop looping after this UTC time, e.g. 2026-11-22T00:00Z")
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    until = datetime.datetime.fromisoformat(a.until.replace("Z", "+00:00")) if a.until else None
    while True:
        watch = json.loads(pathlib.Path(a.watchlist).read_text())  # re-read so edits apply
        n = one_round(watch, out, base=a.loop)
        print(f"{utcnow().isoformat(timespec='seconds')} round done ({n} of {len(watch)} URLs due)", flush=True)
        if not a.loop or (until and utcnow() >= until):
            break
        # wait by the wall clock in short steps: time.sleep's clock stops while the machine is
        # suspended, which once delayed a round by the length of the suspend (3 hours, Nov 17-18)
        wake = utcnow() + datetime.timedelta(seconds=a.loop)
        while utcnow() < wake:
            time.sleep(min(60, max(1, (wake - utcnow()).total_seconds())))


if __name__ == "__main__":
    main()
