"""Tests for the mass/volume converters."""

# pylint: disable=missing-function-docstring

import pytest

from alcohol_calculator.converters import AlcoholConverter, Converter, WaterConverter


def test_alcohol_mass_to_volume() -> None:
    assert AlcoholConverter.convert_mass_to_volume(mass=100) == pytest.approx(125)


def test_alcohol_volume_to_mass() -> None:
    assert AlcoholConverter.convert_volume_to_mass(volume=125) == pytest.approx(100)


@pytest.mark.parametrize("mass", [0, 1, 100, 1000])
def test_alcohol_round_trip(mass: float) -> None:
    volume = AlcoholConverter.convert_mass_to_volume(mass=mass)

    assert AlcoholConverter.convert_volume_to_mass(volume=volume) == pytest.approx(mass)


def test_water_density_makes_mass_and_volume_equal() -> None:
    assert WaterConverter.convert_mass_to_volume(mass=300) == pytest.approx(300)
    assert WaterConverter.convert_volume_to_mass(volume=1000) == pytest.approx(1000)


def test_custom_density() -> None:
    converter = Converter(density=2.0)

    assert converter.convert_mass_to_volume(mass=10) == pytest.approx(5)
    assert converter.convert_volume_to_mass(volume=5) == pytest.approx(10)


def test_zero_density_is_rejected() -> None:
    converter = Converter(density=0)

    with pytest.raises(ValueError, match="Density cannot be zero"):
        converter.convert_mass_to_volume(mass=10)


def test_none_mass_is_rejected() -> None:
    with pytest.raises(ValueError, match="should not be None"):
        AlcoholConverter.convert_mass_to_volume(mass=None)
