#!/usr/bin/env python3
"""Generate the standard derivative images from the canonical logo.

The single source of truth for the TORO Server logo is ``svg/TORO.svg``
in this repository. Every raster image used anywhere (favicons, touch
icons, PWA icons, the Minecraft server icon, the Discord server icon)
must be produced from that file with this script, never edited or
copied by hand.

Usage:
    python3 tools/generate_derivatives.py

Requirements: cairosvg and Pillow.

The script writes the derivatives into ``derivatives/`` together with
``derivatives/manifest.json``, which records the SHA-256 hash of the
canonical SVG and of every generated file. To verify that an image in
use is current, regenerate the derivatives and compare hashes, or
compare the file in use against the hash recorded in the manifest.
"""

import hashlib
import io
import json
from pathlib import Path

import cairosvg
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
CANONICAL = ROOT / "svg" / "TORO.svg"
OUT_DIR = ROOT / "derivatives"

# name -> (width, height, note about where the size comes from)
LGBT_SOURCE = ROOT / "svg" / "LGBTORO.svg"

PLAIN_SIZES = {
    "icon-1024.png": (1024, 1024),
    "icon-512.png": (512, 512),
    "icon-192.png": (192, 192),
    "icon-180.png": (180, 180),
    "server-icon-64.png": (64, 64),  # Minecraft server-icon.png is 64x64 PNG
    "favicon-32.png": (32, 32),
}
MASKABLE_NAME = "maskable-512.png"
MASKABLE_SIZE = 512
MASKABLE_SCALE = 0.7  # keep the logo inside the maskable safe zone
ICO_NAME = "favicon.ico"
ICO_SIZES = [(16, 16), (32, 32), (48, 48)]


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def render(svg_path: Path, size: int) -> Image.Image:
    buf = io.BytesIO()
    cairosvg.svg2png(url=str(svg_path), write_to=buf,
                     output_width=size, output_height=size)
    buf.seek(0)
    return Image.open(buf).convert("RGB")


def render_maskable(svg_path: Path) -> Image.Image:
    bg = Image.new("RGB", (MASKABLE_SIZE, MASKABLE_SIZE), "white")
    px = bg.load()
    for x in range(MASKABLE_SIZE // 2):
        for y in range(MASKABLE_SIZE):
            px[x, y] = (0, 0, 0)
    inner = int(MASKABLE_SIZE * MASKABLE_SCALE)
    logo = render(svg_path, inner)
    offset = (MASKABLE_SIZE - inner) // 2
    bg.paste(logo, (offset, offset))
    return bg


def main() -> None:
    OUT_DIR.mkdir(exist_ok=True)
    canonical_bytes = CANONICAL.read_bytes()
    entries = {}

    for name, (w, h) in PLAIN_SIZES.items():
        img = render(CANONICAL, w)
        path = OUT_DIR / name
        img.save(path)
        entries[name] = {
            "width": w,
            "height": h,
            "sha256": sha256(path.read_bytes()),
        }

    maskable_path = OUT_DIR / MASKABLE_NAME
    render_maskable(CANONICAL).save(maskable_path)
    entries[MASKABLE_NAME] = {
        "width": MASKABLE_SIZE,
        "height": MASKABLE_SIZE,
        "sha256": sha256(maskable_path.read_bytes()),
    }

    inverse_path = OUT_DIR / "server-icon-64-inverse.png"
    from PIL import ImageChops
    base64_img = render(CANONICAL, 64)
    ImageChops.invert(base64_img).save(inverse_path)
    entries["server-icon-64-inverse.png"] = {
        "width": 64,
        "height": 64,
        "sha256": sha256(inverse_path.read_bytes()),
    }

    lgb_path = OUT_DIR / "lgbtoro-64.png"
    render(LGBT_SOURCE, 64).save(lgb_path)
    entries["lgbtoro-64.png"] = {
        "width": 64,
        "height": 64,
        "sha256": sha256(lgb_path.read_bytes()),
    }

    ico_path = OUT_DIR / ICO_NAME
    render(CANONICAL, 256).save(ico_path, format="ICO", sizes=ICO_SIZES)
    entries[ICO_NAME] = {
        "sizes": [list(s) for s in ICO_SIZES],
        "sha256": sha256(ico_path.read_bytes()),
    }

    manifest = {
        "canonical": "svg/TORO.svg",
        "canonical_sha256": sha256(canonical_bytes),
        "derivatives": entries,
    }
    (OUT_DIR / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {len(entries)} derivatives and manifest.json")
    print(f"Canonical SHA-256: {manifest['canonical_sha256']}")


if __name__ == "__main__":
    main()
