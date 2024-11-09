from alcohol_calculator.alcohol_convert_const import density_diff
from alcohol_calculator.calculation_functions import (
    alcohol_70_percent_to_grams,
    calculate_from_alcohol_grams,
    calculate_from_water_grams,
    calculate_total_volume,
    calculate_total_volume_in_grams,
    dilution_formula_from_final_to_initial,
)
from alcohol_calculator.converters import AlcoholConverter, WaterConverter


def numbers_are_almost_equal(a: float, b: float) -> bool:
    """Check if two numbers are almost equal, with a precision of 1 decimal place"""
    return round(a, ndigits=1) == round(b, ndigits=1)


def test_dilution_formula() -> None:
    assert numbers_are_almost_equal(
        dilution_formula_from_final_to_initial(ml_alcohol_70=100, density_diff=density_diff), 72.92
    )
    assert numbers_are_almost_equal(
        dilution_formula_from_final_to_initial(ml_alcohol_70=500, density_diff=density_diff), 364.58
    )


def test_convertion() -> None:
    assert AlcoholConverter.convert_mass_to_volume(mass=100) == 125
    assert AlcoholConverter.convert_volume_to_mass(volume=125) == 100
    assert WaterConverter.convert_mass_to_volume(mass=300) == 300
    assert WaterConverter.convert_volume_to_mass(volume=1000) == 1000


def test_calculate() -> None:
    assert calculate_total_volume(final_70_alcohol_in_ml=500) == (364.58, 135.42)
    assert calculate_total_volume(final_70_alcohol_in_ml=100) == (72.92, 27.08)


def test_calculate_from_water_grams() -> None:
    assert numbers_are_almost_equal(calculate_from_water_grams(water_grams=27.08, density_diff=density_diff), 58.34)
    assert numbers_are_almost_equal(calculate_from_water_grams(water_grams=135.42, density_diff=density_diff), 291.66)


def test_calculate_from_alcohol_grams() -> None:
    assert numbers_are_almost_equal(
        calculate_from_alcohol_grams(alcohol_grams=291.66, density_diff=density_diff), 135.42
    )
    assert numbers_are_almost_equal(calculate_from_alcohol_grams(alcohol_grams=58.34, density_diff=density_diff), 27.08)


def test_alcohol_70_weigth() -> None:
    assert numbers_are_almost_equal(alcohol_70_percent_to_grams(volume=100), 86)


def test_total_amount_on_grams() -> None:
    assert calculate_total_volume_in_grams(final_70_alcohol_in_ml=500) == (291.66, 135.42)
    assert calculate_total_volume_in_grams(final_70_alcohol_in_ml=100) == (58.34, 27.08)
