from alcohol_calculator.converters import AlcoholConverter, WaterConverter
from alcohol_calculator.main import (
    alcohol_70_percent_to_grams,
    calculate_from_alcohol_grams,
    calculate_from_water_grams,
    calculate_total_volume,
    dilution_formula,
)


def test_dilution_formula() -> None:
    assert dilution_formula(500) == 364.58


def test_convertion() -> None:
    assert AlcoholConverter.convert_mass_to_volume(100) == 125
    assert AlcoholConverter.convert_volume_to_mass(125) == 100
    assert WaterConverter.convert_mass_to_volume(100) == 100
    assert WaterConverter.convert_volume_to_mass(1000) == 1000


def test_calculate() -> None:
    assert calculate_total_volume(500) == (364.58, 135.42)
    assert calculate_total_volume(100) == (72.92, 27.08)


def test_calculate_from_water_grams() -> None:
    assert calculate_from_water_grams(27.08) == 72.92
    assert calculate_from_water_grams(135.42) == 364.58


def test_calculate_from_alcohol_grams() -> None:
    assert calculate_from_alcohol_grams(72.92) == 27.08
    assert calculate_from_alcohol_grams(364.58) == 135.42


def test_alcohol_70_weigth() -> None:
    assert alcohol_70_percent_to_grams(volume=100) == 86
