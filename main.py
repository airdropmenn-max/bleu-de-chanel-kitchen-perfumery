#!/usr/bin/env python3
"""Write the Kitchen Perfumery (Bleu de Chanel inspired) entry text."""

import os
from pathlib import Path

ENTRY = (
    "Bleu-style kitchen perfume, 20.00 g (20% oils); lemon and grapefruit lead. "
    "Weigh: Top, bright: lemon 0.90 g, mint 0.35 g. "
    "Heart, juicy-spicy: grapefruit 0.85 g, ginger 0.45 g. "
    "Base, dry woods: cedarwood 0.70 g, sandalwood 0.55 g, incense 0.20 g. "
    "Plus perfumer's alcohol (not vodka) 16.00 g. "
    "Stir base + half the alcohol in a clean small glass, rest 10 minutes, "
    "then add heart, top, and remaining alcohol. "
    "Funnel into a clean 30 ml spray bottle, leaving shake room; cap, shake 30 seconds, label with date. "
    "Macerate 3 weeks cool and dark, away from flame, shaking gently every few days; "
    "chill 2 hours and coffee-filter if cloudy. "
    "Patch test: dab a little finished perfume on inner forearm, wait 24 hours, "
    "and stop if it itches or burns."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 800 or ENTRY.endswith("\n"):
        raise ValueError("entry must be 1-800 characters with no trailing newline")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
