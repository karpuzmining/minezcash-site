#!/usr/bin/env python3
"""Fetch a ZEC/USD snapshot for the home-mining worked example. Writes data/market.json."""
import json, urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "market.json"
URL = "https://api.coingecko.com/api/v3/simple/price?ids=zcash&vs_currencies=usd&include_last_updated_at=true"
TZ = ZoneInfo("America/New_York")

def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "minezcash.org market snapshot"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.load(r)
    z = data["zcash"]
    updated = datetime.fromtimestamp(z["last_updated_at"], tz=TZ)
    prev = json.loads(OUT.read_text()) if OUT.exists() else {}
    snap = {
        "fetched_on": updated.isoformat(timespec="seconds"),
        "fetched_on_label": updated.strftime("%b %-d, %Y, %-I:%M %p America/New_York"),
        "zec_usd": z["usd"],
        "price_source": "CoinGecko",
        "price_source_url": URL,
        "network_hashrate_gsols": prev.get("network_hashrate_gsols", 44.24),
        "network_hashrate_as_of": prev.get("network_hashrate_as_of", "Nov 27, 2026"),
        "block_subsidy_zec": 0.520833,
        "miner_share_of_subsidy": 0.8,
        "block_time_seconds": 25,
    }
    OUT.write_text(json.dumps(snap, indent=2) + "\n")
    print("wrote", OUT, snap["zec_usd"], snap["fetched_on_label"])

if __name__ == "__main__":
    main()
