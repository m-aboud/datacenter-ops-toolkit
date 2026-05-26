"""Unified CLI for dc-ops toolkit."""
from __future__ import annotations

import argparse
import json
import sys

from dc_ops.calculators import (
    cooling_btu,
    generator_load_margin,
    pue,
    rack_capacity,
    ups_runtime,
)


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="dc-ops", description="Data center ops toolkit")

    # Common flags shared by every subcommand
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="Emit raw JSON (default: pretty)")

    sub = p.add_subparsers(dest="cmd", required=True)

    g = sub.add_parser("generator-margin", parents=[common], help="Generator load margin & utilization")
    g.add_argument("--kw", type=float, required=True, help="Generator rated kW")
    g.add_argument("--current", type=float, required=True, help="Current load kW")
    g.add_argument("--additional", type=float, default=0.0, help="Planned additional load kW")

    u = sub.add_parser("ups-runtime", parents=[common], help="UPS runtime estimate")
    u.add_argument("--battery-ah", type=float, required=True)
    u.add_argument("--load-kw", type=float, required=True)
    u.add_argument("--voltage", type=float, default=480.0)
    u.add_argument("--efficiency", type=float, default=0.92)
    u.add_argument("--dod", type=float, default=0.8, help="Depth of discharge (0-1)")

    r = sub.add_parser("rack-capacity", parents=[common], help="Rack power capacity per circuit")
    r.add_argument("--circuit-a", type=float, required=True)
    r.add_argument("--voltage", type=float, default=230.0)
    r.add_argument("--phases", type=int, choices=[1, 3], default=1)
    r.add_argument("--pf", type=float, default=0.95, help="Power factor")
    r.add_argument("--derate", type=float, default=0.8, help="Continuous-load derating")

    c = sub.add_parser("cooling-btu", parents=[common], help="Required cooling capacity")
    c.add_argument("--it-kw", type=float, required=True)
    c.add_argument("--extra-kw", type=float, default=0.0)
    c.add_argument("--redundancy", type=float, default=1.25)

    pu = sub.add_parser("pue", parents=[common], help="Power Usage Effectiveness")
    pu.add_argument("--total-kw", type=float, required=True)
    pu.add_argument("--it-kw", type=float, required=True)

    return p


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)

    if args.cmd == "generator-margin":
        result = generator_load_margin(args.kw, args.current, args.additional)
    elif args.cmd == "ups-runtime":
        result = ups_runtime(args.battery_ah, args.load_kw, args.voltage,
                             args.efficiency, args.dod)
    elif args.cmd == "rack-capacity":
        result = rack_capacity(args.circuit_a, args.voltage, args.phases,
                               args.pf, args.derate)
    elif args.cmd == "cooling-btu":
        result = cooling_btu(args.it_kw, args.extra_kw, args.redundancy)
    elif args.cmd == "pue":
        result = pue(args.total_kw, args.it_kw)
    else:  # pragma: no cover
        raise SystemExit(f"unknown command: {args.cmd}")

    data = result.to_dict()
    if args.json:
        print(json.dumps(data))
    else:
        width = max(len(k) for k in data) + 2
        for k, v in data.items():
            print(f"{k:<{width}} {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
