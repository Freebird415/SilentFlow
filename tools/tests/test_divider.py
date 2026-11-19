"""Unit tests for hardware/设计计算/divider.py (standard library only)."""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DIVIDER = ROOT / "hardware" / "设计计算" / "divider.py"


def load_divider():
    spec = importlib.util.spec_from_file_location("silentflow_divider", DIVIDER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {DIVIDER}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TestDivider(unittest.TestCase):
    def setUp(self) -> None:
        self.divider = load_divider()

    def test_vout_for_nominal_ratio(self) -> None:
        vout = self.divider.vout_for(100_000, 18_700, 0.79)
        self.assertAlmostEqual(vout, 5.014599, places=5)

    def test_vout_for_meeting_recommendation(self) -> None:
        # 会议推荐 43k/8.2k；datasheet VFB 0.8V typ
        vout = self.divider.vout_for(43_000, 8_200, 0.8)
        self.assertAlmostEqual(vout, 4.995122, places=5)

    def test_vout_for_rejects_zero_bottom(self) -> None:
        with self.assertRaises(ValueError):
            self.divider.vout_for(100_000, 0, 0.79)

    def test_e96_range_is_sorted_and_bounded(self) -> None:
        values = self.divider.e96_values(1_000, 1_000_000)
        self.assertTrue(values)
        self.assertEqual(values, sorted(values))
        self.assertIn(1_000, values)
        self.assertIn(1_000_000, values)
        self.assertTrue(all(1_000 <= value <= 1_000_000 for value in values))

    def test_fmt_ohm(self) -> None:
        self.assertEqual(self.divider.fmt_ohm(100), "100")
        self.assertEqual(self.divider.fmt_ohm(2_210), "2.21k")
        self.assertEqual(self.divider.fmt_ohm(11_800), "11.8k")
        self.assertEqual(self.divider.fmt_ohm(1_000_000), "1M")


if __name__ == "__main__":
    unittest.main()
