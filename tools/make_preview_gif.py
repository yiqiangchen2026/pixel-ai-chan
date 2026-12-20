#!/usr/bin/env python3
"""
Generate crisp nearest-neighbor upscaled animated GIF previews and showcase strips
from side2 (256x128, 2 rows x 4 cols) 64x64 sprite sheets.

License: MIT License (pixel-ai-chan contributors)
"""

from __future__ import annotations

import argparse
from pathlib import Path
from PIL import Image


def make_gif(
    sheet_path: Path,
    out_gif: Path,
    cell: int = 64,
    row: int = 0,
    scale: int = 4,
    duration_ms: int = 180,
) -> None:
    sheet = Image.open(sheet_path).convert("RGBA")
    cols = sheet.width // cell
    frames: list[Image.Image] = []
    for c in range(cols):
        crop = sheet.crop((c * cell, row * cell, (c + 1) * cell, (row + 1) * cell))
        up = crop.resize((cell * scale, cell * scale), Image.Resampling.NEAREST)
        frames.append(up)

    out_gif.parent.mkdir(parents=True, exist_ok=True)
    frames[0].save(
        out_gif,
        save_all=True,
        append_images=frames[1:],
        duration=duration_ms,
        loop=0,
        disposal=2,
        transparency=0,
    )


def make_showcase(
    sheet_path: Path,
    out_png: Path,
    cell: int = 64,
    scale: int = 4,
    bg_hex: str = "#F5F2EB",
) -> None:
    sheet = Image.open(sheet_path).convert("RGBA")
    up = sheet.resize((sheet.width * scale, sheet.height * scale), Image.Resampling.NEAREST)
    bg = Image.new("RGBA", (up.width + 32, up.height + 32), bg_hex)
    bg.alpha_composite(up, (16, 16))
    out_png.parent.mkdir(parents=True, exist_ok=True)
    bg.convert("RGB").save(out_png)


def main() -> None:
    parser = argparse.ArgumentParser(description="Create crisp pixel preview GIF & showcase PNG.")
    parser.add_argument("--sheet", required=True, type=Path, help="Path to 256x128 side2 sprite sheet")
    parser.add_argument("--out-gif", required=True, type=Path, help="Output animated GIF path")
    parser.add_argument("--out-showcase", type=Path, default=None, help="Optional output showcase PNG")
    parser.add_argument("--cell", type=int, default=64)
    parser.add_argument("--row", type=int, default=0, help="Row index (0=Right, 1=Left)")
    parser.add_argument("--scale", type=int, default=4)
    parser.add_argument("--duration-ms", type=int, default=180)
    args = parser.parse_args()

    make_gif(args.sheet, args.out_gif, args.cell, args.row, args.scale, args.duration_ms)
    if args.out_showcase:
        make_showcase(args.sheet, args.out_showcase, args.cell, args.scale)
    print(f"Saved preview GIF: {args.out_gif}")
    if args.out_showcase:
        print(f"Saved showcase PNG: {args.out_showcase}")


if __name__ == "__main__":
    main()
