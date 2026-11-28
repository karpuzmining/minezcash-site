#!/usr/bin/env python3
"""Render the MineZEC Open Graph share images with headless Chrome.

Outputs:
  assets/og/minezec-og.png         1200x630  (og:image)
  assets/og/minezec-og-square.png  1200x1200
"""
from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TPL = Path(__file__).resolve().parent / "og" / "card.html"
OUT_DIR = ROOT / "assets" / "og"
INTER = Path(
    "/usr/share/fonts/truetype/sand-box/google/Inter/"
    "Inter-VariableFont_opsz,wght.ttf"
)
CHROME = shutil.which("google-chrome") or shutil.which("google-chrome-stable") or shutil.which("chromium")


def render(shape: str, width: int, height: int, dest: Path) -> None:
    if not CHROME:
        raise SystemExit("chrome/chromium not found")
    if not INTER.is_file():
        raise SystemExit(f"Inter font not found: {INTER}")
    html = (
        TPL.read_text()
        .replace("__INTER__", INTER.as_uri())
        .replace("__SHAPE__", shape)
    )
    with tempfile.TemporaryDirectory(prefix="minezec-og-") as tmp:
        tmp_path = Path(tmp)
        html_path = tmp_path / "card.html"
        shot_path = tmp_path / "shot.png"
        html_path.write_text(html)
        # Render at 2x and downscale so the hexagon edges stay clean.
        scale = 2
        cmd = [
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--no-sandbox",
            "--font-render-hinting=medium",
            f"--force-device-scale-factor={scale}",
            f"--window-size={width},{height}",
            f"--screenshot={shot_path}",
            html_path.as_uri(),
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        from PIL import Image

        im = Image.open(shot_path).convert("RGB")
        if im.size != (width, height):
            im = im.resize((width, height), Image.Resampling.LANCZOS)
        dest.parent.mkdir(parents=True, exist_ok=True)
        im.save(dest, format="PNG", optimize=True)
        size = dest.stat().st_size
        print(f"wrote {dest.relative_to(ROOT)} {im.size[0]}x{im.size[1]} {size} bytes")
        if dest.name == "minezec-og.png" and size > 300_000:
            raise SystemExit(f"{dest.name} is {size} bytes, over the 300 KB target")


def main() -> None:
    render("wide", 1200, 630, OUT_DIR / "minezec-og.png")
    render("square", 1200, 1200, OUT_DIR / "minezec-og-square.png")


if __name__ == "__main__":
    main()
