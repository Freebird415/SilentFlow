#!/usr/bin/env python3
"""Compare an EasyEDA/Protel2 netlist with the authoritative connection CSV.

The CSV is `hardware/schematic/电气连接表.csv`.  The netlist can be exported
from EasyEDA Pro (Protel2 / .net).  This tool is intentionally stdlib-only so
Wang Zhenlin / Codex can run it in the repository without installing anything.

Usage:
    python tools/check_netlist.py --netlist path/to/SilentFlow.net
    python tools/check_netlist.py --netlist path/to/net --strict
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CSV = ROOT / "hardware" / "schematic" / "电气连接表.csv"
KEY_NETS = [
    "VIN_RAW", "VIN_F", "VIN", "GND", "SW", "BST", "BST_C", "EN", "PG",
    "VCC", "FB", "FB_NODE", "R1_TOP", "VOUT_CORE", "VOUT_LOAD", "SNUB", "LED_A",
]
DNP_MARKERS = ("DNP",)
NC_NETS = {"NC", "NO_CONNECT", "NO CONNECT", "N/C"}


def _is_optional(ref: str) -> bool:
    """Test points are useful but not required for the electrical check."""
    return ref.upper().startswith("TP_")


def load_expected(path: Path, include_testpoints: bool = False) -> dict[tuple[str, str], str]:
    expected: dict[tuple[str, str], str] = {}
    duplicates: list[str] = []
    with path.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            ref = (row.get("refdes") or "").strip()
            pin = (row.get("pin") or "").strip()
            net = (row.get("net") or "").strip()
            note = (row.get("note") or "").strip()
            if not ref or not pin or not net:
                continue
            if any(marker in note.upper() for marker in DNP_MARKERS):
                continue
            if net.upper() in NC_NETS:
                continue
            if not include_testpoints and _is_optional(ref):
                continue
            key = (ref, pin)
            if key in expected and expected[key] != net:
                duplicates.append(f"{ref}.{pin}: {expected[key]} vs {net}")
            expected[key] = net
    if duplicates:
        raise ValueError("CSV has conflicting pin rows:\n  " + "\n  ".join(duplicates))
    return expected


def load_netlist(path: Path) -> dict[str, set[tuple[str, str]]]:
    nets: dict[str, set[tuple[str, str]]] = defaultdict(set)
    current: str | None = None
    pattern = re.compile(r"^([A-Za-z0-9_]+)-([A-Za-z0-9]+)(?:\s|$)")
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = raw.strip()
        if not line:
            continue
        if line == "(":
            current = None
            continue
        if line == ")":
            current = None
            continue
        if current is None:
            current = line.strip().strip('"')
            continue
        match = pattern.match(line)
        if match:
            nets[current].add((match.group(1), match.group(2)))
    return dict(nets)


def compare(
    csv_path: Path = DEFAULT_CSV,
    netlist_path: Path | None = None,
    include_testpoints: bool = False,
    strict_extra: bool = False,
) -> dict:
    if netlist_path is None:
        raise ValueError("netlist path is required")
    expected = load_expected(csv_path, include_testpoints=include_testpoints)
    nets = load_netlist(netlist_path)

    actual: dict[tuple[str, str], str] = {}
    multiple: list[str] = []
    for net, pins in nets.items():
        for ref, pin in pins:
            key = (ref, pin)
            if key in actual and actual[key] != net:
                multiple.append(f"{ref}.{pin}: {actual[key]} / {net}")
            actual[key] = net

    missing = sorted(set(expected) - set(actual))
    wrong = sorted(
        (key, expected[key], actual[key])
        for key in set(expected) & set(actual)
        if expected[key] != actual[key]
    )
    extras = sorted(set(actual) - set(expected))

    expected_by_net: dict[str, set[tuple[str, str]]] = defaultdict(set)
    for key, net in expected.items():
        expected_by_net[net].add(key)
    key_report = []
    key_ok = True
    for net in KEY_NETS:
        exp = expected_by_net.get(net, set())
        act = set(nets.get(net, set()))
        if include_testpoints:
            exp = {p for p in exp if not _is_optional(p[0])}
            act = {p for p in act if not _is_optional(p[0])}
        missing_key = sorted(exp - act)
        extra_key = sorted(act - exp)
        ok = not missing_key and not extra_key
        key_ok = key_ok and ok
        key_report.append({
            "net": net,
            "ok": ok,
            "expected": len(exp),
            "actual": len(act),
            "missing": missing_key,
            "extra": extra_key,
        })

    ok = not missing and not wrong and not multiple and key_ok
    if strict_extra and extras:
        ok = False
    return {
        "ok": ok,
        "csv": str(csv_path),
        "netlist": str(netlist_path),
        "expected_pins": len(expected),
        "actual_pins": len(actual),
        "missing": missing,
        "wrong": wrong,
        "extras": extras,
        "multiple": multiple,
        "key_nets": key_report,
    }


def _fmt_pin(ref: str, pin: str) -> str:
    return f"{ref}.{pin}"


def print_report(result: dict, strict_extra: bool = False) -> None:
    print(f"CSV     : {result['csv']}")
    print(f"Netlist : {result['netlist']}")
    print(f"pins    : expected {result['expected_pins']} / actual {result['actual_pins']}")
    print()
    if result["missing"]:
        print(f"MISSING ({len(result['missing'])}):")
        for ref, pin in result["missing"]:
            print(f"  - {_fmt_pin(ref, pin)}")
    if result["wrong"]:
        print(f"WRONG NET ({len(result['wrong'])}):")
        for (ref, pin), exp, act in result["wrong"]:
            print(f"  - {_fmt_pin(ref, pin)}: expected {exp}, actual {act}")
    if result["multiple"]:
        print(f"MULTIPLE NETS ({len(result['multiple'])}):")
        for item in result["multiple"]:
            print(f"  - {item}")
    if result["extras"]:
        print(f"EXTRA PINS ({len(result['extras'])}):")
        for ref, pin in result["extras"]:
            print(f"  - {_fmt_pin(ref, pin)}")
    print("KEY NETS:")
    for row in result["key_nets"]:
        status = "OK" if row["ok"] else "FAIL"
        print(f"  [{status}] {row['net']}: expected {row['expected']}, actual {row['actual']}")
        if row["missing"]:
            print(f"         missing: {', '.join(_fmt_pin(*p) for p in row['missing'])}")
        if row["extra"]:
            print(f"         extra  : {', '.join(_fmt_pin(*p) for p in row['extra'])}")
    print()
    print("RESULT:", "PASS" if result["ok"] else "FAIL")
    if strict_extra and result["extras"]:
        print("(strict: extra pins are treated as failure)")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV, help="authoritative connection CSV")
    parser.add_argument("--netlist", type=Path, required=True, help="EasyEDA/Protel2 .net file")
    parser.add_argument("--strict", action="store_true", help="also fail on extra pins")
    parser.add_argument("--include-testpoints", action="store_true", help="require TP_* pins too")
    args = parser.parse_args(argv)
    try:
        result = compare(args.csv, args.netlist, args.include_testpoints, args.strict)
    except Exception as exc:  # noqa: BLE001 - CLI should print a clean error
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print_report(result, strict_extra=args.strict)
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
