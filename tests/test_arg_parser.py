"""Tests for the command line argument parser."""

# pylint: disable=missing-function-docstring

import pytest

from alcohol_calculator.arg_parser import parse_args


@pytest.mark.parametrize(
    ("flag", "value"),
    [
        ("--alcohol_mass", 100),
        ("--alcohol_ml", 125),
        ("--water_mass", 30),
        ("--water_ml", 30),
        ("--total_volume", 500),
        ("--total_mass", 100),
    ],
)
def test_parse_single_argument(flag: str, value: float) -> None:
    args = parse_args([flag, str(value)])

    assert getattr(args, flag.removeprefix("--")) == pytest.approx(value)


@pytest.mark.parametrize(
    ("flag", "value"),
    [
        ("--alcohol_mass", 100),
        ("--total_volume", 500),
    ],
)
def test_unused_arguments_are_none(flag: str, value: float) -> None:
    args = parse_args([flag, str(value)])

    provided = flag.removeprefix("--")
    others = {
        "alcohol_mass",
        "alcohol_ml",
        "water_mass",
        "water_ml",
        "total_volume",
        "total_mass",
    } - {provided}

    assert all(getattr(args, name) is None for name in others)


def test_arguments_are_required() -> None:
    with pytest.raises(SystemExit) as exc_info:
        parse_args([])

    assert exc_info.value.code == 2


def test_arguments_are_mutually_exclusive() -> None:
    with pytest.raises(SystemExit) as exc_info:
        parse_args(["--total_volume", "500", "--total_mass", "500"])

    assert exc_info.value.code == 2


def test_non_numeric_value_is_rejected() -> None:
    with pytest.raises(SystemExit) as exc_info:
        parse_args(["--total_volume", "not-a-number"])

    assert exc_info.value.code == 2


def test_negative_values_are_parsed() -> None:
    # Negative inputs are accepted by argparse; the handlers decide what to do with them.
    args = parse_args(["--total_volume", "-100"])

    assert args.total_volume == pytest.approx(-100)
