"""Unit tests for tools/check_netlist.py (standard library only)."""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHECKER = ROOT / "tools" / "check_netlist.py"


def load_checker():
    spec = importlib.util.spec_from_file_location("silentflow_check_netlist", CHECKER)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {CHECKER}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


CSV = """block,refdes,pin,net,function,note
a,U1,1,VIN,test,
a,R1,1,FB,test,
a,R1,2,GND,test,
a,DNP1,1,NC,test,DNP
a,TP_X,1,VIN,test point,
"""

MATCH = """(
VIN
U1-1 FOOTPRINT
)
(
FB
R1-1 FOOTPRINT
)
(
GND
R1-2 FOOTPRINT
)
"""

WRONG = """(
VIN
U1-1 FOOTPRINT
R1-1 FOOTPRINT
)
(
GND
R1-2 FOOTPRINT
)
"""


class TestCheckNetlist(unittest.TestCase):
    def setUp(self) -> None:
        self.checker = load_checker()

    def _run(self, netlist: str):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            csv_path = root / "conn.csv"
            net_path = root / "board.net"
            csv_path.write_text(CSV, encoding="utf-8")
            net_path.write_text(netlist, encoding="utf-8")
            return self.checker.compare(csv_path, net_path)

    def test_match(self) -> None:
        result = self._run(MATCH)
        self.assertTrue(result["ok"], result)
        self.assertEqual(result["expected_pins"], 3)
        self.assertEqual(result["actual_pins"], 3)

    def test_wrong_net_is_detected(self) -> None:
        result = self._run(WRONG)
        self.assertFalse(result["ok"])
        self.assertTrue(result["wrong"] or result["missing"])

    def test_dnp_and_testpoint_are_ignored(self) -> None:
        result = self._run(MATCH)
        # DNP1 and TP_X must not appear as missing.
        self.assertEqual(result["missing"], [])


if __name__ == "__main__":
    unittest.main()
