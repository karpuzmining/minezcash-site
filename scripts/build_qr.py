#!/usr/bin/env python3
"""Generate static ZIP 321 QR SVGs for the donation addresses."""
from pathlib import Path
import segno

# Addresses must match index.html exactly. Do not alter.
U1 = "u1wjqgm5ux0xf0g47xwnn0h5c8jk0hpe7auje26d7dnsut30v7dh90akq48v339h33tghfvjrx6rfdj78mryux2e6qsdgs4cvwtpucekcmszgur22upnhvg5dhz5k89p0yg92ly09y2xkyp40q7fgw6uhvxuq2wdnt4pf35w6fjqnf9s0g"
T1 = "t1S3Xfe5iqCWz9HZLtUaaxcbZ84j6NbPVg2"

ASSETS = Path(__file__).resolve().parent.parent / "assets"
CODES = (("qr-u1.svg", U1), ("qr-t1.svg", T1))


def main() -> None:
    ASSETS.mkdir(exist_ok=True)
    for name, addr in CODES:
        uri = "zcash:" + addr
        qr = segno.make(uri, error="m")
        qr.save(
            ASSETS / name,
            kind="svg",
            xmldecl=True,
            scale=8,
            border=4,
            dark="#0B0B0F",
            light="#FFFFFF",
            svgclass=None,
            lineclass=None,
        )
        print(f"wrote {name} ({qr.designator}) {uri[:32]}…")


if __name__ == "__main__":
    main()
