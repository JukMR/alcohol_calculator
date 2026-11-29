"""Tests for the input handlers and the argument dispatcher."""

# pylint: disable=missing-function-docstring

import argparse

import pytest
from pydantic import ValidationError

from alcohol_calculator.custom_types import Results
from alcohol_calculator.main import Handler, Parser


def make_args(**overrides: float | None) -> argparse.Namespace:
    """Build a namespace with every CLI option present, as argparse does."""
    values: dict[str, float | None] = {
        "alcohol_mass": None,
        "alcohol_ml": None,
        "water_mass": None,
        "water_ml": None,
        "total_volume": None,
        "total_mass": None,
    }
    values.update(overrides)
    return argparse.Namespace(**values)


def test_handle_total_volume() -> None:
    result = Handler.handle_total_volume(total_volume=500)

    assert result.alcohol_ml == pytest.approx(364.58, abs=0.01)
    assert result.alcohol_grams == pytest.approx(291.67, abs=0.01)
    assert result.water_ml == pytest.approx(135.42, abs=0.01)
    assert result.water_mass == pytest.approx(135.42, abs=0.01)


def test_handle_total_grams() -> None:
    result = Handler.handle_total_grams(total_grams=100)

    assert result.alcohol_ml == pytest.approx(85.37, abs=0.01)
    assert result.alcohol_grams == pytest.approx(68.29, abs=0.01)
    assert result.water_ml == pytest.approx(31.71, abs=0.01)
    assert result.water_mass == pytest.approx(31.71, abs=0.01)


def test_handle_alcohol_mass() -> None:
    result = Handler.handle_alcohol_mass(alcohol_mass=100)

    assert result.alcohol_ml == pytest.approx(125)
    assert result.alcohol_grams == pytest.approx(100)
    assert result.water_ml == pytest.approx(46.43, abs=0.01)
    assert result.water_mass == pytest.approx(46.43, abs=0.01)


def test_handle_alcohol_ml() -> None:
    result = Handler.handle_alcohol_ml(alcohol_ml=125)

    assert result.alcohol_ml == pytest.approx(125)
    assert result.alcohol_grams == pytest.approx(100)
    assert result.water_ml == pytest.approx(46.43, abs=0.01)
    assert result.water_mass == pytest.approx(46.43, abs=0.01)


@pytest.mark.parametrize("water", [10, 30, 135.42])
def test_handle_water(water: float) -> None:
    result = Handler.handle_water(water_value=water)

    assert result.water_mass == pytest.approx(water)
    assert result.water_ml == pytest.approx(water)


def test_handle_water_matches_total_volume_water() -> None:
    total = Handler.handle_total_volume(total_volume=500)
    from_water = Handler.handle_water(water_value=total.water_mass)

    assert from_water.alcohol_grams == pytest.approx(total.alcohol_grams)
    assert from_water.water_mass == pytest.approx(total.water_mass)


def test_alcohol_mass_and_volume_handlers_are_consistent() -> None:
    from_mass = Handler.handle_alcohol_mass(alcohol_mass=100)
    from_volume = Handler.handle_alcohol_ml(alcohol_ml=125)

    assert from_mass.alcohol_grams == pytest.approx(from_volume.alcohol_grams)
    assert from_mass.alcohol_ml == pytest.approx(from_volume.alcohol_ml)
    assert from_mass.water_mass == pytest.approx(from_volume.water_mass)
    assert from_mass.water_ml == pytest.approx(from_volume.water_ml)


@pytest.mark.parametrize(
    ("option", "value"),
    [
        ("total_volume", 500),
        ("total_mass", 100),
        ("alcohol_mass", 100),
        ("alcohol_ml", 125),
        ("water_mass", 30),
        ("water_ml", 30),
    ],
)
def test_parser_dispatches_each_option(option: str, value: float, capsys: pytest.CaptureFixture[str]) -> None:
    Parser().parse_args(args=make_args(**{option: value}))

    output = capsys.readouterr().out
    assert "Alcohol 96% needed:" in output
    assert "Water needed:" in output
    assert "Total is going to be:" in output


def test_parser_rejects_missing_arguments() -> None:
    with pytest.raises(ValueError, match="No arguments were provided"):
        Parser().parse_args(args=make_args())


def test_parser_accepts_zero_volume(capsys: pytest.CaptureFixture[str]) -> None:
    Parser().parse_args(args=make_args(total_volume=0))

    output = capsys.readouterr().out
    assert "Alcohol 96% needed: 0.0 g, 0.0 ml" in output


def test_print_message_format(capsys: pytest.CaptureFixture[str]) -> None:
    result = Results(alcohol_ml=364.58, alcohol_grams=291.67, water_mass=135.42, water_ml=135.42)

    Parser().print_message(result=result)

    assert capsys.readouterr().out.splitlines() == [
        "🍺 Alcohol 96% needed: 291.67 g, 364.58 ml",
        "💧 Water needed: 135.42 g, 135.42 ml",
        "Total is going to be: 427.09 g, 500.0 ml",
    ]


def test_results_model_rejects_invalid_values() -> None:
    with pytest.raises(ValidationError):
        Results(alcohol_ml="not-a-number", alcohol_grams=1, water_mass=1, water_ml=1)
