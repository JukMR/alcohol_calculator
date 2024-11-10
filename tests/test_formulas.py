import pytest

from alcohol_calculator.alcohol_convert_const import DENSITY_DIFF
from alcohol_calculator.calculation_functions import (
    alcohol_70_percent_to_grams,
    calculate_from_alcohol_grams,
    calculate_from_water_grams,
    calculate_total_volume,
    calculate_total_volume_in_grams,
    dilution_formula_from_final_to_initial,
)
from alcohol_calculator.converters import AlcoholConverter, WaterConverter
from alcohol_calculator.custom_types import Results
from alcohol_calculator.main import Parser


def numbers_are_almost_equal(a: float, b: float) -> bool:
    """Check if two numbers are almost equal, with a precision of 1 decimal place"""
    error_tolerance: float = 0.0139
    return abs(a - b) <= error_tolerance


@pytest.mark.parametrize(
    "ml_alcohol_70, expected_alcohol_ml",
    [
        (100, 72.92),
        (500, 364.58),
    ],
)
def test_dilution_formula(ml_alcohol_70: float, expected_alcohol_ml: float) -> None:
    assert numbers_are_almost_equal(
        dilution_formula_from_final_to_initial(ml_alcohol_70=ml_alcohol_70, density_diff=DENSITY_DIFF),
        expected_alcohol_ml,
    )


def test_convertion() -> None:
    assert AlcoholConverter.convert_mass_to_volume(mass=100) == 125
    assert AlcoholConverter.convert_volume_to_mass(volume=125) == 100
    assert WaterConverter.convert_mass_to_volume(mass=300) == 300
    assert WaterConverter.convert_volume_to_mass(volume=1000) == 1000


@pytest.mark.parametrize(
    "final_70_alcohol_ml, expected_alcohol_ml, expected_water_ml",
    [
        (500, 364.58, 135.42),
        (100, 72.92, 27.08),
    ],
)
def test_calculate(final_70_alcohol_ml: float, expected_alcohol_ml: float, expected_water_ml: float) -> None:
    assert numbers_are_almost_equal(expected_alcohol_ml + expected_water_ml, final_70_alcohol_ml), "Bad input test data"

    alcohol_ml, water_ml = calculate_total_volume(final_70_alcohol_in_ml=final_70_alcohol_ml)
    assert (round(alcohol_ml, ndigits=2), round(water_ml, ndigits=2)) == (expected_alcohol_ml, expected_water_ml)


@pytest.mark.parametrize(
    "water_g, expected_alcohol_g",
    [
        (27.08, 58.34),
        (135.42, 291.66),
    ],
)
def test_calculate_from_water_grams(water_g: float, expected_alcohol_g: float) -> None:
    assert numbers_are_almost_equal(
        calculate_from_water_grams(water_grams=water_g, density_diff=DENSITY_DIFF), expected_alcohol_g
    )


@pytest.mark.parametrize(
    "alcohol_g, expected_water_g",
    [
        (291.66, 135.42),
        (58.34, 27.08),
    ],
)
def test_calculate_from_alcohol_grams(alcohol_g: float, expected_water_g: float) -> None:
    assert numbers_are_almost_equal(
        calculate_from_alcohol_grams(alcohol_grams=alcohol_g, density_diff=DENSITY_DIFF), expected_water_g
    )


def test_alcohol_70_weigth() -> None:
    assert numbers_are_almost_equal(alcohol_70_percent_to_grams(volume=100), 86)


@pytest.mark.parametrize(
    "total_volume, expected_alcohol_g, expected_water_g",
    [
        (100, 58.33, 27.08),
        (500, 291.67, 135.42),
    ],
)
def test_total_amount_on_grams(total_volume: float, expected_alcohol_g: float, expected_water_g: float) -> None:
    alcohol_g, water_g = calculate_total_volume_in_grams(final_70_alcohol_in_ml=total_volume)
    assert (round(alcohol_g, ndigits=2), round(water_g, ndigits=2)) == (expected_alcohol_g, expected_water_g)


@pytest.mark.parametrize(
    "total_grams, total_volume",
    [
        (10, 11.71),
        (100, 117.07),
    ],
)
def test_total_amount_on_ml_equal_on_grams(total_grams: float, total_volume: float) -> None:
    parser_instance: Parser = Parser()
    result_grams: Results = parser_instance._handle_total_grams(total_grams=total_grams)
    result_ml: Results = parser_instance._handle_total_volume(total_volume=total_volume)

    assert numbers_are_almost_equal(result_grams.alcohol_grams, result_ml.alcohol_grams)
    assert numbers_are_almost_equal(result_grams.water_mass, result_ml.water_mass)
    assert numbers_are_almost_equal(result_grams.alcohol_ml, result_ml.alcohol_ml)
    assert numbers_are_almost_equal(result_grams.water_ml, result_ml.water_ml)
