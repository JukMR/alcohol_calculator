"""Tests for the calculation functions."""

# pylint: disable=missing-function-docstring

import pytest

from alcohol_calculator.alcohol_convert_const import DENSITY_DIFF
from alcohol_calculator.calculation_functions import (
    alcohol_70_percent_to_grams,
    calculate_from_alcohol_grams,
    calculate_from_alcohol_ml,
    calculate_from_water_grams,
    calculate_from_water_ml,
    calculate_total_volume,
    calculate_total_volume_in_grams,
    dilution_formula_from_final_to_initial,
)


@pytest.mark.parametrize("ml_alcohol_70", [0, 1, 100, 500, 1000])
def test_dilution_formula_is_proportional(ml_alcohol_70: float) -> None:
    result = dilution_formula_from_final_to_initial(ml_alcohol_70=ml_alcohol_70, density_diff=DENSITY_DIFF)

    assert result == pytest.approx(ml_alcohol_70 * 70 / 96)


def test_dilution_formula_with_zero_volume_is_zero() -> None:
    assert dilution_formula_from_final_to_initial(ml_alcohol_70=0, density_diff=DENSITY_DIFF) == 0


@pytest.mark.parametrize(("volume", "expected_grams"), [(0, 0), (100, 86), (500, 430), (1000, 860)])
def test_alcohol_70_percent_to_grams(volume: float, expected_grams: float) -> None:
    assert alcohol_70_percent_to_grams(volume=volume) == pytest.approx(expected_grams)


@pytest.mark.parametrize("alcohol_grams", [1, 10, 100, 291.66])
def test_calculate_from_alcohol_grams_matches_ml(alcohol_grams: float) -> None:
    alcohol_ml = alcohol_grams / 0.8

    assert calculate_from_alcohol_grams(alcohol_grams=alcohol_grams, density_diff=DENSITY_DIFF) == pytest.approx(
        calculate_from_alcohol_ml(alcohol_ml=alcohol_ml, density_diff=DENSITY_DIFF)
    )


@pytest.mark.parametrize("alcohol_ml", [0, 1, 125, 364.58])
def test_calculate_from_alcohol_ml(alcohol_ml: float) -> None:
    water_grams = calculate_from_alcohol_ml(alcohol_ml=alcohol_ml, density_diff=DENSITY_DIFF)

    # The water is the remaining volume once the alcohol is diluted to 70%.
    expected = alcohol_ml / DENSITY_DIFF * (1 - DENSITY_DIFF)
    assert water_grams == pytest.approx(expected)


@pytest.mark.parametrize("water_value", [1, 10, 27.08, 135.42])
def test_calculate_from_water_ml_matches_grams(water_value: float) -> None:
    assert calculate_from_water_ml(water_ml=water_value, density_diff=DENSITY_DIFF) == pytest.approx(
        calculate_from_water_grams(water_grams=water_value, density_diff=DENSITY_DIFF)
    )


def test_calculate_from_water_grams_rejects_zero() -> None:
    with pytest.raises(ValueError, match="greater than 0"):
        calculate_from_water_grams(water_grams=0, density_diff=DENSITY_DIFF)


@pytest.mark.parametrize("total_volume", [1, 10, 100, 500, 1000])
def test_total_volume_parts_add_up(total_volume: float) -> None:
    alcohol_ml, water_ml = calculate_total_volume(final_70_alcohol_in_ml=total_volume)

    assert alcohol_ml == pytest.approx(total_volume * DENSITY_DIFF)
    assert alcohol_ml + water_ml == pytest.approx(total_volume)


@pytest.mark.parametrize("total_volume", [1, 10, 100, 500, 1000])
def test_total_volume_in_grams_matches_converted_ml(total_volume: float) -> None:
    alcohol_ml, water_ml = calculate_total_volume(final_70_alcohol_in_ml=total_volume)
    alcohol_grams, water_grams = calculate_total_volume_in_grams(final_70_alcohol_in_ml=total_volume)

    assert alcohol_grams == pytest.approx(alcohol_ml * 0.8)
    assert water_grams == pytest.approx(water_ml)
