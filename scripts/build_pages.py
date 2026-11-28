#!/usr/bin/env python3
"""Stamp the shared header and footer into every page.

Bodies live in templates/pages/<slug>.html and may contain {{root}}.
This script needs no third-party packages. Run from the repo root:

    python3 scripts/build_pages.py

Local CSS and JS URLs get a ?v=<sha256-8> query so caches (including
Cloudflare) pick up a new file after a deploy. The hashboard background
in site.css is stamped the same way.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TPL = ROOT / "templates"
SITE = "https://minezcash.org"

PAGES = [
    {
        "slug": "index",
        "out": "index.html",
        "root": "",
        "path": "/",
        "title": "Zcash home mining — a permissionless way to acquire ZEC | minezcash.org",
        "description": "A guide to Zcash home mining and heat reuse: garage setups, hardware, pools, hosted mining and hashrate rental. Mining is permissionless acquisition, the foundation of the Zcash privacy stack.",
        "scripts": [],
        "nav": "index",
        "show_donate": False,
    },
    {
        "slug": "home-mining",
        "out": "home-mining/index.html",
        "root": "../",
        "path": "/home-mining/",
        "title": "Zcash home mining and heat reuse | minezcash.org",
        "description": "How to run a Zcash miner at home: 240 V garage setups, a worked electricity-cost example, smaller 120 V machines, and heat reuse.",
        "scripts": [],
        "nav": "home",
    },
    {
        "slug": "hosting",
        "out": "hosting/index.html",
        "root": "../",
        "path": "/hosting/",
        "title": "Hosted Zcash mining | minezcash.org",
        "description": "Hosted mining for Zcash ASICs: what a facility handles, and current hosting providers listed with an affiliate disclosure.",
        "scripts": [],
        "nav": "hosting",
    },
    {
        "slug": "rental",
        "out": "rental/index.html",
        "root": "../",
        "path": "/rental/",
        "title": "Zcash hashrate rental | minezcash.org",
        "description": "How Equihash hashrate rental works for Zcash: marketplaces, costs, and pointing rented hash at a pool.",
        "scripts": [],
        "nav": "rental",
    },
    {
        "slug": "pools",
        "out": "pools/index.html",
        "root": "../",
        "path": "/pools/",
        "title": "Zcash mining pools — privacy tiers | minezcash.org",
        "description": "A directory of Zcash mining pools grouped by privacy: no-account pools first, then account pools, with fees, payout schemes and shielded-payout notes.",
        "scripts": ["calculator.js"],
        "nav": "pools",
    },
    {
        "slug": "how-it-works",
        "out": "how-it-works/index.html",
        "root": "../",
        "path": "/how-it-works/",
        "title": "How Zcash mining works | minezcash.org",
        "description": "How Zcash mining, decentralization and on-chain voting work, and what mining does and does not hide.",
        "scripts": [],
        "nav": "how",
    },
    {
        "slug": "guide",
        "out": "guide/index.html",
        "root": "../",
        "path": "/guide/",
        "title": "Zcash mining step-by-step guide | minezcash.org",
        "description": "A here's-how guide from choosing a path to shielding payouts: home, hosted or rental mining, wallets, pools and privacy notes.",
        "scripts": [],
        "nav": "guide",
    },
    {
        "slug": "calculator",
        "out": "calculator/index.html",
        "root": "../",
        "path": "/calculator/",
        "title": "Zcash mining calculator | minezcash.org",
        "description": "Estimate Zcash mining revenue and electricity cost. Figures change with difficulty and price and are not a promise of profit.",
        "scripts": ["calculator.js"],
        "nav": "calc",
    },
    {
        "slug": "faq",
        "out": "faq/index.html",
        "root": "../",
        "path": "/faq/",
        "title": "Zcash mining FAQ | minezcash.org",
        "description": "Answers to common Zcash mining questions: pools, home setups, NU7, voting, and what mining does not hide.",
        "scripts": [],
        "nav": "faq",
    },
]

NAV_SLOTS = ("how", "home", "guide", "pools", "calc", "hosting", "rental", "faq", "research", "donate")


def file_ver(path: Path, length: int = 8) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:length]


def stamp_css_image_urls() -> None:
    """Append ?v=<hash> to local images referenced from site.css."""
    css = ROOT / "assets" / "site.css"
    text = css.read_text()
    pattern = re.compile(
        r'url\((["\'])(img/[^"\'?)]+\.svg)(?:\?v=[0-9a-f]+)?\1\)'
    )

    def repl(m: re.Match[str]) -> str:
        quote, rel = m.group(1), m.group(2)
        ver = file_ver(ROOT / "assets" / rel)
        return f"url({quote}{rel}?v={ver}{quote})"

    new_text, n = pattern.subn(repl, text)
    if n and new_text != text:
        css.write_text(new_text)


def subst(template: str, mapping: dict[str, str]) -> str:
    out = template
    # replace longer keys first so {{nav_attr_how}} isn't broken by {{nav}}
    for key, val in sorted(mapping.items(), key=lambda kv: -len(kv[0])):
        out = out.replace("{{" + key + "}}", val)
    return out


def script_tags(root: str, extras: list[str], include_donate: bool = True) -> str:
    files = list(extras)
    if include_donate:
        files.append("donate.js")
    files += ["nav.js", "analytics.js"]
    # de-dupe, keep order
    seen = set()
    tags = []
    for name in files:
        if name in seen:
            continue
        seen.add(name)
        ver = file_ver(ROOT / "assets" / name)
        tags.append(f'<script src="{root}assets/{name}?v={ver}" defer></script>')
    return "\n".join(tags)


def build() -> None:
    stamp_css_image_urls()
    css_ver = file_ver(ROOT / "assets" / "site.css")
    header = (TPL / "header.html").read_text()
    footer = (TPL / "footer.html").read_text()
    written = []
    leftover = []
    for page in PAGES:
        body = (TPL / "pages" / f"{page['slug']}.html").read_text()
        nav = {f"nav_{slot}": "" for slot in NAV_SLOTS}
        nav["nav_attr_how"] = ""
        current = page["nav"]
        if current == "how":
            nav["nav_attr_how"] = ' aria-current="page"'
        elif current in NAV_SLOTS:
            nav[f"nav_{current}"] = ' aria-current="page"'
        mapping = {
            "title": page["title"],
            "description": page["description"],
            "canonical": SITE + page["path"],
            "root": page["root"],
            "css_ver": css_ver,
            "scripts": script_tags(page["root"], page["scripts"], page.get("show_donate", True)),
            **nav,
        }
        donate_tpl = (TPL / "partials" / "donate.html").read_text()
        mapping["donate_block"] = subst(donate_tpl, mapping) if page.get("show_donate", True) else ""
        html = subst(header, mapping) + "\n" + subst(body, mapping) + "\n" + subst(footer, mapping)
        if "{{" in html:
            leftover.append((page["slug"], html[html.find("{{"):html.find("{{")+40]))
        dest = ROOT / page["out"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(html)
        written.append(page["out"])
    print(f"wrote {len(written)} pages:")
    for w in written:
        print(" ", w)
    if leftover:
        raise SystemExit("unresolved placeholders: " + repr(leftover))


if __name__ == "__main__":
    build()
