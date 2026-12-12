#!/usr/bin/env python3
"""open-weights-watch news monitor.

Fetches Google News RSS for a fixed set of queries, diffs against
watch/state/seen.json, and prints ONLY new items. No output = nothing new.
Deterministic: output depends only on (new items since last tick).
"""
import json, os, sys, urllib.parse, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE_DIR = os.path.join(ROOT, "watch", "state")
SEEN = os.path.join(STATE_DIR, "seen.json")
FAILLOG = os.path.join(STATE_DIR, "failures.log")
MAX_SEEN = 5000
MAX_ITEMS_PER_TICK = 25

QUERIES = [
    ("open-weights", '"open-weight" OR "open weights" AI model'),
    ("trace-act", '"TRACE Act" AI'),
    ("export-controls", 'AI model weights export controls'),
    ("kill-switch", 'AI kill switch bill Congress'),
    ("state-bills", 'state AI bill open source model restriction'),
    ("platforms", 'Hugging Face model restriction OR GitHub AI model takedown'),
    ("kyc-ai", 'AI KYC identity verification model download'),
    ("cyber-attribution", 'open-weight model cyberattack attribution exploit'),
]

UA = "Mozilla/5.0 (X11; Linux x86_64) open-weights-watch/1.0"

def fetch(query):
    url = ("https://news.google.com/rss/search?q=" + urllib.parse.quote(query)
           + "&hl=en-US&gl=US&ceid=US:en")
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=25) as resp:
        return resp.read()

def parse_items(data):
    # XXE note: feeds come from a fixed HTTPS source (news.google.com) over a
    # pinned query list; stdlib ElementTree does not resolve external entities.
    # Risk accepted for this watcher; switch to defusedxml if sources ever change.
    items = []
    try:
        root = ET.fromstring(data)
    except ET.ParseError:
        return items
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        link = (it.findtext("link") or "").strip()
        pub = (it.findtext("pubDate") or "").strip()
        guid = (it.findtext("guid") or link).strip()
        if title and guid:
            items.append({"guid": guid, "title": title, "link": link, "pub": pub})
    return items

def main():
    os.makedirs(STATE_DIR, exist_ok=True)
    seen = {}
    if os.path.exists(SEEN):
        try:
            with open(SEEN) as f:
                seen = json.load(f)
        except Exception:
            seen = {}
    new_items = []
    failures = 0
    for name, q in QUERIES:
        try:
            items = parse_items(fetch(q))
            if not items and name == "open-weights":
                failures += 1
            for it in items:
                if it["guid"] not in seen:
                    it["query"] = name
                    new_items.append(it)
        except Exception as e:
            failures += 1
            with open(FAILLOG, "a") as f:
                f.write(f"{datetime.now(timezone.utc).isoformat()} {name}: {e}\n")
    # mark seen (insertion-ordered; prune oldest beyond MAX_SEEN)
    for it in new_items:
        seen[it["guid"]] = {"q": it["query"], "title": it["title"][:120]}
    while len(seen) > MAX_SEEN:
        seen.pop(next(iter(seen)))
    tmp = SEEN + ".tmp"
    with open(tmp, "w") as f:
        json.dump(seen, f)
    os.replace(tmp, SEEN)

    if failures == len(QUERIES):
        print("open-weights-watch monitor: ALL FEEDS FAILED this tick "
              f"({failures}/{len(QUERIES)}); see watch/state/failures.log")
        return
    shown = new_items[:MAX_ITEMS_PER_TICK]
    if not shown:
        return
    print(f"open-weights-watch: {len(new_items)} new item(s)"
          + (f" (showing {len(shown)})" if len(new_items) > len(shown) else ""))
    for it in shown:
        print(f"- [{it['title']}]({it['link']}) | query: {it['query']} | published: {it['pub']}")

if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        # Consumer closed the pipe (e.g. | head); nothing to do.
        try:
            sys.stdout.close()
        finally:
            os._exit(0)
