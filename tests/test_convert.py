"""Tests for convert.py."""

import pytest

from convert import (
    LITERS_PER_CUBIC_FOOT,
    METERS_PER_FOOT,
    cfs_to_lps,
    convert,
    feet_to_meters,
    lps_to_cfs,
    main,
    meters_to_feet,
)


def test_constants_are_consistent() -> None:
    assert LITERS_PER_CUBIC_FOOT == pytest.approx((METERS_PER_FOOT**3) * 1000)


@pytest.mark.parametrize(
    ("feet", "expected_meters"),
    [
        (0.0, 0.0),
        (1.0, 0.3048),
        (10.0, 3.048),
        (-5.0, -1.524),
        (100.0, 30.48),
    ],
)
def test_feet_to_meters(feet: float, expected_meters: float) -> None:
    assert feet_to_meters(feet) == pytest.approx(expected_meters)


@pytest.mark.parametrize(
    ("meters", "expected_feet"),
    [
        (0.0, 0.0),
        (0.3048, 1.0),
        (1.0, 3.2808399),
        (-1.524, -5.0),
        (30.48, 100.0),
    ],
)
def test_meters_to_feet(meters: float, expected_feet: float) -> None:
    assert meters_to_feet(meters) == pytest.approx(expected_feet)


@pytest.mark.parametrize(
    ("cfs", "expected_lps"),
    [
        (0.0, 0.0),
        (1.0, 28.316846592),
        (10.0, 283.16846592),
        (-2.5, -70.79211648),
    ],
)
def test_cfs_to_lps(cfs: float, expected_lps: float) -> None:
    assert cfs_to_lps(cfs) == pytest.approx(expected_lps)


@pytest.mark.parametrize(
    ("lps", "expected_cfs"),
    [
        (0.0, 0.0),
        (28.316846592, 1.0),
        (100.0, 3.5314667),
        (-70.79211648, -2.5),
    ],
)
def test_lps_to_cfs(lps: float, expected_cfs: float) -> None:
    assert lps_to_cfs(lps) == pytest.approx(expected_cfs)


@pytest.mark.parametrize("value", [0.0, 1.0, 42.5, -12.34, 1e6])
def test_round_trips(value: float) -> None:
    assert meters_to_feet(feet_to_meters(value)) == pytest.approx(value)
    assert feet_to_meters(meters_to_feet(value)) == pytest.approx(value)
    assert lps_to_cfs(cfs_to_lps(value)) == pytest.approx(value)
    assert cfs_to_lps(lps_to_cfs(value)) == pytest.approx(value)


@pytest.mark.parametrize(
    ("value", "from_unit", "to_unit", "expected"),
    [
        (10, "ft", "m", 3.048),
        (10, "FEET", "Meters", 3.048),
        (3.048, "m", "ft", 10.0),
        (1, "cfs", "lps", 28.316846592),
        (1, "ft3/s", "L/s", 28.316846592),
        (28.316846592, "lps", "cfs", 1.0),
    ],
)
def test_convert_dispatch(
    value: float, from_unit: str, to_unit: str, expected: float
) -> None:
    assert convert(value, from_unit, to_unit) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("value", "from_unit", "to_unit"),
    [
        (10.0, "ft", "ft"),
        (10.0, "feet", "ft"),
        (3.5, "m", "meters"),
        (2.0, "cfs", "ft3/s"),
        (5.0, "lps", "L/s"),
    ],
)
def test_convert_same_unit_returns_unchanged(
    value: float, from_unit: str, to_unit: str
) -> None:
    assert convert(value, from_unit, to_unit) == value


@pytest.mark.parametrize("bad_value", [float("nan"), float("inf"), float("-inf")])
def test_convert_rejects_non_finite_values(bad_value: float) -> None:
    with pytest.raises(ValueError, match="finite"):
        convert(bad_value, "ft", "m")
    with pytest.raises(ValueError, match="finite"):
        convert(bad_value, "ft", "ft")


@pytest.mark.parametrize(
    ("from_unit", "to_unit"),
    [
        ("ft", "lps"),
        ("cfs", "m"),
        ("yards", "m"),
        ("ft", "km"),
    ],
)
def test_convert_rejects_invalid_units(from_unit: str, to_unit: str) -> None:
    with pytest.raises(ValueError):
        convert(1.0, from_unit, to_unit)


def test_cli_valid_conversion(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["10", "ft", "m"])
    captured = capsys.readouterr()
    assert exit_code == 0
    assert float(captured.out.strip()) == pytest.approx(3.048)


def test_cli_negative_value(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["-1", "cfs", "lps"])
    captured = capsys.readouterr()
    assert exit_code == 0
    assert float(captured.out.strip()) == pytest.approx(-28.316846592)


def test_cli_invalid_unit_exits_with_error() -> None:
    with pytest.raises(SystemExit) as exc_info:
        main(["1", "ft", "lps"])
    assert exc_info.value.code == 2
