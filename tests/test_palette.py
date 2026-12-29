"""Bambu palette tests.

Run with:  python3 -m unittest discover -s tests -v
"""
from __future__ import annotations

import json
import math
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate  # noqa: E402

PALETTE = json.loads((ROOT / "palette" / "bambu.json").read_text())
ACCENTS = validate.ACCENTS


class TestPalette(unittest.TestCase):
    def test_flavors_and_tokens(self):
        ids = [t["id"] for t in PALETTE["tokens"]]
        self.assertEqual(len(ids), 24)
        for flavor, fdata in PALETTE["flavors"].items():
            self.assertEqual(set(fdata["colors"]), set(ids), flavor)

    def test_hex_matches_rgb(self):
        for flavor, fdata in PALETTE["flavors"].items():
            for tok, d in fdata["colors"].items():
                hex_str = "#%02x%02x%02x" % tuple(d["rgb"])
                self.assertEqual(d["hex"], hex_str, f"{flavor}/{tok}")

    def test_oklch_round_trip(self):
        for flavor, fdata in PALETTE["flavors"].items():
            for tok, d in fdata["colors"].items():
                self.assertEqual(
                    validate.oklch_to_srgb(*d["oklch"]),
                    tuple(d["rgb"]),
                    f"{flavor}/{tok}",
                )

    def test_contrast_is_reproducible(self):
        for flavor, fdata in PALETTE["flavors"].items():
            base = tuple(fdata["colors"]["base"]["rgb"])
            for tok, d in fdata["colors"].items():
                calc = validate.contrast(tuple(d["rgb"]), base)
                self.assertAlmostEqual(d["contrast"], calc, delta=0.02, msg=f"{flavor}/{tok}")

    def test_wcag_targets(self):
        for flavor, fdata in PALETTE["flavors"].items():
            c = fdata["colors"]
            self.assertGreaterEqual(c["text"]["contrast"], 7.0, f"{flavor} text AAA")
            self.assertGreaterEqual(c["subtext1"]["contrast"], 4.5, f"{flavor} subtext1 AA")
            for tok in ACCENTS:
                self.assertGreaterEqual(c[tok]["contrast"], 4.0, f"{flavor} {tok}")

    def test_generated_files_up_to_date(self):
        res = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "generate.py"), "--check"],
            capture_output=True, text=True,
        )
        self.assertEqual(res.returncode, 0, res.stderr)


if __name__ == "__main__":
    unittest.main()
