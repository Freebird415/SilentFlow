#!/usr/bin/env python3
"""反馈分压候选计算（名义值）。

VOUT = VREF * (1 + RTOP / RBOTTOM)

只做数学枚举，不包含：
- VREF 公差（必须查 datasheet）
- 电阻公差（1% / 0.1%）
- 负载调整率、温度漂移
- 测量表误差

用法：
    python hardware/设计计算/divider.py
    python hardware/设计计算/divider.py --vout 5 --vref 0.8 --limit 20
    python hardware/设计计算/divider.py --max-error 0.1 --limit 30

VREF 默认 0.8V（datasheet 内部参考 typ）；datasheet 式(1) 用 0.792V；
产品页 0.79V 为约值。最终必须结合公差/仿真/实测。
"""

from __future__ import annotations

import argparse

# E96 系列（1% 常见；0.1% 也有同系列）
E96 = [
    100, 102, 105, 107, 110, 113, 115, 118, 121, 124,
    127, 130, 133, 137, 140, 143, 147, 150, 154, 158,
    162, 165, 169, 174, 178, 182, 187, 191, 196, 200,
    205, 210, 215, 221, 226, 232, 237, 243, 249, 255,
    261, 267, 274, 280, 287, 294, 301, 309, 316, 324,
    332, 340, 348, 357, 365, 374, 383, 392, 402, 412,
    422, 432, 442, 453, 464, 475, 487, 499, 511, 523,
    536, 549, 562, 576, 590, 604, 619, 634, 649, 665,
    681, 698, 715, 732, 750, 768, 787, 806, 825, 845,
    866, 887, 909, 931, 953, 976,
]


def e96_values(min_ohm: int, max_ohm: int) -> list[int]:
    values: list[int] = []
    decade = 0
    while 10 ** decade <= max_ohm:
        mult = 10 ** decade
        for base in E96:
            value = base * mult
            if min_ohm <= value <= max_ohm:
                values.append(value)
        decade += 1
    return sorted(set(values))


def vout_for(rtop: float, rbottom: float, vref: float) -> float:
    """Nominal VOUT for a feedback divider."""
    if rbottom <= 0:
        raise ValueError("rbottom must be positive")
    return vref * (1.0 + rtop / rbottom)


def fmt_ohm(value: int) -> str:
    if value >= 1_000_000:
        return f"{value / 1_000_000:g}M"
    if value >= 1_000:
        return f"{value / 1_000:g}k"
    return str(value)


def main() -> int:
    parser = argparse.ArgumentParser(description="E96 feedback divider candidates (nominal)")
    parser.add_argument("--vout", type=float, default=5.0, help="target output voltage (V)")
    parser.add_argument("--vref", type=float, default=0.8, help="feedback reference voltage (V; datasheet 0.8V typ, Eq.1 0.792V)")
    parser.add_argument("--min-ohm", type=int, default=1_000, help="minimum resistor value (ohm)")
    parser.add_argument("--max-ohm", type=int, default=1_000_000, help="maximum resistor value (ohm)")
    parser.add_argument("--max-error", type=float, default=0.5, help="max nominal error (%%)")
    parser.add_argument("--limit", type=int, default=20, help="number of rows to print")
    args = parser.parse_args()

    if args.vout <= 0 or args.vref <= 0:
        parser.error("--vout and --vref must be positive")
    if args.max_error <= 0:
        parser.error("--max-error must be positive")

    values = e96_values(args.min_ohm, args.max_ohm)
    if not values:
        parser.error("no E96 values in the requested range")

    ideal_ratio = args.vout / args.vref - 1.0
    rows: list[tuple[float, int, int, float]] = []

    for rtop in values:
        for rbottom in values:
            vout = vout_for(rtop, rbottom, args.vref)
            error = (vout - args.vout) / args.vout * 100.0
            if abs(error) <= args.max_error:
                rows.append((abs(error), rtop, rbottom, vout))

    rows.sort(key=lambda row: (row[0], row[1] + row[2]))

    print(f"target VOUT = {args.vout:.4f} V")
    print(f"VREF        = {args.vref:.4f} V (datasheet 0.8V typ; Eq.1 0.792V)")
    print(f"ideal RTOP/RBOTTOM = {ideal_ratio:.6f}")
    print(f"range       = {fmt_ohm(args.min_ohm)} .. {fmt_ohm(args.max_ohm)} (E96)")
    print(f"filter      = |nominal error| <= {args.max_error:.3f}%")
    print()
    print(f"{'#':>3}  {'RTOP':>8}  {'RBOTTOM':>8}  {'VOUT (V)':>9}  {'error (%)':>9}")
    print("-" * 52)

    if not rows:
        print("no candidate in range; widen --max-error or resistor range")
        return 0

    for index, (_, rtop, rbottom, vout) in enumerate(rows[: args.limit], 1):
        error = (vout - args.vout) / args.vout * 100.0
        print(f"{index:>3}  {fmt_ohm(rtop):>8}  {fmt_ohm(rbottom):>8}  {vout:>9.4f}  {error:>+9.4f}")

    print()
    print("NOTE: nominal only. Add VREF tolerance, resistor tolerance, load regulation,")
    print("      temperature drift and meter uncertainty before claiming <= +/-0.5%.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
