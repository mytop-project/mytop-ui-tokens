#!/usr/bin/env python3
"""Checks design/tokens.json: structure, hex format, and (for information) contrast.

Step 1 of the migration plan only transcribes today's values, so this fails on a malformed file and on a hex that is not
#RRGGBB, and PRINTS WCAG ratios for text pairs without failing on them: no palette is chosen yet (tracker #206), and the
candidate light sets are what the apps ship. Once Mech picks a palette, `GATES` below becomes a failing check.
"""
import json, re, sys
from pathlib import Path

HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")
# (foreground, background, minimum ratio) per palette; empty until a palette is chosen.
GATES = {}
INFO = [("text_primary", "background", 4.5), ("text_primary", "surface", 4.5), ("text_secondary", "surface", 4.5),
        ("on_accent", "accent", 4.5), ("on_background", "background", 4.5), ("on_primary", "primary", 4.5)]


def lin(c):
    c /= 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def lum(h):
    r, g, b = (int(h[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def ratio(a, b):
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def main(path):
    doc = json.loads(Path(path).read_text())
    errors = []
    palettes = {}
    for scheme, group in doc["colors"].items():
        for name, table in group.items():
            palettes[f"{scheme}.{name}"] = table
            for role, value in table.items():
                if not HEX.match(value):
                    errors.append(f"colors.{scheme}.{name}.{role}: {value!r} is not #RRGGBB")
    for name, value in doc["product_accents"].items():
        if not name.startswith("_") and value is not None and not HEX.match(value):
            errors.append(f"product_accents.{name}: {value!r} is not #RRGGBB")
    for section in ("spacing_dp", "shape_dp"):
        for app, table in doc[section].items():
            for k, v in table.items():
                if not isinstance(v, int) or v <= 0:
                    errors.append(f"{section}.{app}.{k}: {v!r} is not a positive integer")
    for pal, table in palettes.items():
        for fg, bg, floor in INFO:
            if fg in table and bg in table:
                r = ratio(table[fg], table[bg])
                print(f"{pal}: {fg} on {bg} = {r:.2f}:1 ({'ok' if r >= floor else 'below ' + str(floor)}, information only)")
    for pal, gates in GATES.items():
        for fg, bg, floor in gates:
            if ratio(palettes[pal][fg], palettes[pal][bg]) < floor:
                errors.append(f"{pal}: {fg} on {bg} is below {floor}:1")
    for e in errors:
        print("ERROR", e, file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "design/tokens.json"))
