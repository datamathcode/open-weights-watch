#!/usr/bin/env python3
"""Congress.gov API v3 bill lookup helper for open-weights-watch sweeps.

Usage:
    python3 watch/bill_api.py S 3062 [--titles] [--summaries] [--json]
    python3 watch/bill_api.py "S.5051" "H.R.9925" [--congress 119]

Prints a compact status summary per bill; --json prints full raw JSON.
The API key is fetched from the CONGRESS_API_KEY env var or 1Password item
`congressdotgov-api-key` (service account); it is never printed.
"""
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

ROOT_URL = "https://api.congress.gov/v3"
# billType enum per the official openapi.yaml — note Senate is 's', NOT 'sr'.
BILL_TYPES = {"hr", "s", "hjres", "sjres", "hconres", "sconres", "hres", "sres"}
DEFAULT_CONGRESS = 119


def get_api_key():
    key = os.environ.get("CONGRESS_API_KEY", "")
    if key:
        return key.strip()
    # Service-account op read; source .env first if needed. Never echo the value.
    env = dict(os.environ)
    if not env.get("OP_SERVICE_ACCOUNT_TOKEN"):
        envfile = "/opt/data/.env"
        if os.path.exists(envfile):
            for line in open(envfile, encoding="utf-8", errors="replace"):
                if line.startswith("OP_SERVICE_ACCOUNT_TOKEN="):
                    env["OP_SERVICE_ACCOUNT_TOKEN"] = line.split("=", 1)[1].strip().strip('"\'')
    p = subprocess.run(
        ["op", "item", "get", "congressdotgov-api-key", "--vault",
         "Shared with OpenBot", "--fields", "credential", "--reveal",
         "--format", "json"],
        capture_output=True, text=True, env=env, timeout=60)
    if p.returncode != 0:
        sys.exit(f"key retrieval failed (op exit {p.returncode}): {p.stderr.strip()[:200]}")
    d = json.loads(p.stdout)
    val = d.get("value", "")
    if not val:
        # --fields shape returns a bare field object
        val = d.get("credential", d.get("value", ""))
    if not val:
        sys.exit("key retrieval returned empty value")
    return val


def parse_bill(arg):
    """Accept 'S 3062', 'S.3062', 'H.R.9925', 'hr-9925'. Return (billType, number)."""
    m = re.match(r"^\s*([A-Za-z.]*)\s*[-.]?\s*(\d+)\s*$", arg)
    if not m:
        sys.exit(f"cannot parse bill id {arg!r}; use e.g. 'S 3062' or 'H.R.9925'")
    head, num = m.group(1), m.group(2)
    if not head:
        sys.exit(f"no chamber in {arg!r}; prefix with S or H.R.")
    norm = re.sub(r"[^a-z]", "", head.lower())
    # map common spellings onto the API enum
    mapping = {"s": "s", "sr": None, "house": "hr", "hr": "hr", "hres": "hres",
               "sjres": "sjres", "hjres": "hjres", "hconres": "hconres",
               "sconres": "sconres", "sres": "sres"}
    if norm in ("s", "sr"):  # 'sr' is NOT a valid enum value; the API uses 's'
        btype = "s"
    elif norm == "hr":
        btype = "hr"
    else:
        btype = mapping.get(norm, None)
    if btype not in BILL_TYPES:
        sys.exit(f"bill type {head!r} -> enum {btype} invalid; valid: hr, s, hjres, sjres, hconres, sconres, hres, sres")
    return btype, num


def fetch(url, key):
    # Cloudflare blocks urllib's default User-Agent (error 1010); use a plain UA.
    req = urllib.request.Request(url, headers={
        "X-API-Key": key,
        "User-Agent": "open-weights-watch/1.0 (OSINT research; contact@example.org)",
        "Accept": "application/json",
    })
    for attempt in range(2):  # retry once on latency spikes (open issue #505)
        try:
            with urllib.request.urlopen(req, timeout=45) as r:
                return json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            body = e.read().decode()[:300]
            if e.code in (429, 500, 502, 503, 504) and attempt == 0:
                time.sleep(8)
                continue
            sys.exit(f"HTTP {e.code} on {url.split('?')[0]}: {body}")
        except Exception as e:
            if attempt == 0:
                time.sleep(5)
                continue
            sys.exit(f"fetch failed: {e}")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    if not args:
        print(__doc__)
        sys.exit(1)
    key = get_api_key()
    congress = DEFAULT_CONGRESS
    m = re.search(r"--congress\s*(\d+)", " ".join(sys.argv[1:]))
    if m:
        congress = int(m.group(1))
    for a in args:
        btype, number = parse_bill(a)
        base = f"{ROOT_URL}/bill/{congress}/{btype}/{number}"
        bill = fetch(f"{base}?format=json", key).get("bill") or {}
        if not bill:
            print(f"\n=== {a.upper()}: no data (check chamber/bill type) ===")
            continue
        la = bill.get("latestAction") or {}
        sp = bill.get("sponsorship") or {}
        print(f"\n=== {a.upper()} — {bill.get('title', '(no title)')} ===")
        print(f"  introduced: {bill.get('introducedDate', '?')} | sponsor: "
              f"{sp.get('name', '(null in v3 response — see congress.gov page)')[:40]}")
        print(f"  status:    {bill.get('status', '?')}")
        if la:
            print(f"  latest:    {la.get('actionDate', '?')} — {la.get('text', '')[:120]}")
        cos = bill.get("cosponsorshipCount") or (bill.get("cosponsors", {}) or {}).get("count")
        if cos:
            print(f"  cosponsors: {cos}")
        if "--titles" in flags:
            for t in (fetch(f"{base}/titles?format=json", key).get("titles") or []):
                print(f"  title:     {t.get('title', '')[:100]}")
        if "--summaries" in flags:
            for s in (fetch(f"{base}/summaries?format=json", key).get("summaries") or []):
                txt = (s.get("abstract") or "").replace("\n", " ")
                print(f"  summary:   {txt[:300] if txt else '(empty — summary in progress)'}")
        if "--json" in flags:
            print("\n--- raw JSON ---")
            print(json.dumps(bill, indent=1))


if __name__ == "__main__":
    main()
