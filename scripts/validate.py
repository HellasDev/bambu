#!/usr/bin/env python3
"""Validate palette/bambu.json: OKLCH→sRGB round-trip, contrast, WCAG targets.

Exit code 0 when everything is consistent.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PALETTE = ROOT / "palette" / "bambu.json"

ACCENTS = [
    "vermilion", "persimmon", "kintsugi", "bamboo", "moss",
    "jade", "mizu", "ai_indigo", "fujii", "sakura", "ume", "sand",
]


def oklch_to_srgb(L, C, H):
    h = math.radians(H)
    a = C * math.cos(h)
    b = C * math.sin(h)
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_**3, m_**3, s_**3
    r = +4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    bl = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
    clamp = lambda u: max(0.0, min(1.0, u))
    gam = lambda u: 12.92 * u if u <= 0.0031308 else 1.055 * (u ** (1 / 2.4)) - 0.055
    return tuple(round(gam(clamp(v)) * 255) for v in (r, g, bl))


def rel_lum(rgb):
    def lin(v):
        v /= 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(x) for x in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = rel_lum(a), rel_lum(b)
    if la < lb:
        la, lb = lb, la
    return (la + 0.05) / (lb + 0.05)


def main():
    pal = json.loads(PALETTE.read_text())
    errors = []
    token_ids = [t["id"] for t in pal["tokens"]]

    for flavor, fdata in pal["flavors"].items():
        colors = fdata["colors"]
        if set(colors) != set(token_ids):
            errors.append(f"{flavor}: token set mismatch")
            continue
        base_rgb = tuple(colors["base"]["rgb"])

        for tok, d in colors.items():
            rgb = tuple(d["rgb"])
            ok = d["oklch"]
            if oklch_to_srgb(*ok) != rgb:
                errors.append(f"{flavor}/{tok}: oklch→rgb mismatch ({ok} -> {oklch_to_srgb(*ok)} != {rgb})")
            calc = contrast(rgb, base_rgb)
            if abs(calc - d["contrast"]) > 0.02:
                errors.append(f"{flavor}/{tok}: contrast {d['contrast']} vs calc {calc:.2f}")

        # WCAG targets
        if colors["text"]["contrast"] < 7.0:
            errors.append(f"{flavor}: primary text below AAA ({colors['text']['contrast']}:1)")
        if colors["subtext1"]["contrast"] < 4.5:
            errors.append(f"{flavor}: subtext1 below AA ({colors['subtext1']['contrast']}:1)")
        for tok in ACCENTS:
            if colors[tok]["contrast"] < 4.0:
                errors.append(f"{flavor}: accent {tok} below 4.0:1 ({colors[tok]['contrast']}:1)")

    if errors:
        print("\n".join("FAIL " + e for e in errors), file=sys.stderr)
        print(f"validation failed: {len(errors)} error(s)", file=sys.stderr)
        sys.exit(1)

    print(f"validation OK — {len(pal['flavors'])} flavors × {len(token_ids)} tokens")


if __name__ == "__main__":
    main()
