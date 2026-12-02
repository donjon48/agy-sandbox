"""Unit conversions between feet/meters and cfs/L/s."""

from __future__ import annotations

import argparse
import math
from collections.abc import Callable, Sequence

METERS_PER_FOOT = 0.3048  # Exact international foot definition.
LITERS_PER_CUBIC_FOOT = 28.316846592  # Exact: (0.3048 ** 3) * 1000.

_UNIT_ALIASES: dict[str, str] = {
    "ft": "ft",
    "foot": "ft",
    "feet": "ft",
    "m": "m",
    "meter": "m",
    "meters": "m",
    "metre": "m",
    "metres": "m",
    "cfs": "cfs",
    "ft3/s": "cfs",
    "ft^3/s": "cfs",
    "lps": "lps",
    "l/s": "lps",
}


def feet_to_meters(feet: float) -> float:
    """Convert a length from feet to meters."""
    return feet * METERS_PER_FOOT


def meters_to_feet(meters: float) -> float:
    """Convert a length from meters to feet."""
    return meters / METERS_PER_FOOT


def cfs_to_lps(cfs: float) -> float:
    """Convert a volumetric flow rate from cubic feet per second to liters per second."""
    return cfs * LITERS_PER_CUBIC_FOOT


def lps_to_cfs(lps: float) -> float:
    """Convert a volumetric flow rate from liters per second to cubic feet per second."""
    return lps / LITERS_PER_CUBIC_FOOT


_CONVERSIONS: dict[tuple[str, str], Callable[[float], float]] = {
    ("ft", "m"): feet_to_meters,
    ("m", "ft"): meters_to_feet,
    ("cfs", "lps"): cfs_to_lps,
    ("lps", "cfs"): lps_to_cfs,
}


def _normalize_unit(unit: str) -> str:
    key = unit.strip().lower()
    if key not in _UNIT_ALIASES:
        raise ValueError(f"Unknown unit: {unit!r}")
    return _UNIT_ALIASES[key]


def convert(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a numeric value between supported length or flow-rate units."""
    if not math.isfinite(value):
        raise ValueError(f"Value must be finite, got {value!r}")
    src = _normalize_unit(from_unit)
    dst = _normalize_unit(to_unit)
    if src == dst:
        return value
    func = _CONVERSIONS.get((src, dst))
    if func is None:
        raise ValueError(f"Unsupported conversion: {from_unit!r} to {to_unit!r}")
    return func(value)


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line unit converter."""
    parser = argparse.ArgumentParser(
        description="Convert between feet and meters, or cfs and L/s."
    )
    parser.add_argument("value", type=float, help="Numeric value to convert.")
    parser.add_argument("from_unit", help="Source unit (ft, m, cfs, lps).")
    parser.add_argument("to_unit", help="Target unit (ft, m, cfs, lps).")
    args = parser.parse_args(argv)
    try:
        result = convert(args.value, args.from_unit, args.to_unit)
    except ValueError as exc:
        parser.error(str(exc))
    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
