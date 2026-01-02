#!/usr/bin/env python3
import argparse
from pathlib import Path

from PIL import Image


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Overlay a logo PNG on a base infographic image."
    )
    parser.add_argument("--base", required=True, help="Path to the base image.")
    parser.add_argument("--logo", required=True, help="Path to the logo image.")
    parser.add_argument("--out", required=True, help="Path to the output image.")
    parser.add_argument(
        "--logo-width-ratio",
        type=float,
        default=0.12,
        help="Logo width as a fraction of the base width.",
    )
    parser.add_argument(
        "--margin-ratio",
        type=float,
        default=0.03,
        help="Margin as a fraction of the base width.",
    )
    args = parser.parse_args()

    base_path = Path(args.base)
    logo_path = Path(args.logo)
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    base = Image.open(base_path).convert("RGBA")
    logo = Image.open(logo_path).convert("RGBA")

    target_width = int(base.width * args.logo_width_ratio)
    scale = target_width / logo.width
    target_height = int(logo.height * scale)
    logo = logo.resize((target_width, target_height), Image.LANCZOS)

    margin = int(base.width * args.margin_ratio)
    x = base.width - target_width - margin
    y = base.height - target_height - margin
    base.alpha_composite(logo, (x, y))
    base.save(out_path)


if __name__ == "__main__":
    main()
