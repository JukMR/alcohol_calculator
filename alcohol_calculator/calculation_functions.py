"""Formulas used to dilute 96% alcohol down to 70% alcohol."""

from alcohol_calculator.alcohol_convert_const import DENSITY_DIFF
from alcohol_calculator.converters import AlcoholConverter, WaterConverter
from alcohol_calculator.custom_types import (
    AlcoholGrams,
    AlcoholMililiters,
    Grams,
    Mililiters,
    WaterGrams,
    WaterMililiters,
)


def dilution_formula_from_final_to_initial(ml_alcohol_70: Mililiters, density_diff: float) -> AlcoholMililiters:
    """Calculate how much 96% alcohol is needed to obtain a volume of 70% alcohol.

    Args:
        ml_alcohol_70: the desired volume of 70% alcohol in ml.
        density_diff: ratio between the target and the initial concentration.

    Returns:
        The needed amount of 96% alcohol in ml.
    """
    return ml_alcohol_70 * density_diff


def alcohol_70_percent_to_grams(volume: Mililiters) -> Grams:
    """Convert the volume of 70% alcohol to grams.

    Args:
        volume: the volume of 70% alcohol in ml.

    Returns:
        The mass of 70% alcohol in grams.
    """
    water_amount_grams: Grams = volume * 0.3 * 1  # 30% of water and a density of 1 g/ml
    alcohol_amount_grams: Grams = volume * 0.7 * 0.8  # 70% of alcohol and a density of 0.8 g/ml

    return water_amount_grams + alcohol_amount_grams


def calculate_from_alcohol_grams(alcohol_grams: AlcoholGrams, density_diff: float) -> WaterGrams:
    """Calculate how much water (in grams) is needed for the given amount of alcohol."""
    alcohol_ml = AlcoholConverter.convert_mass_to_volume(mass=alcohol_grams)

    return calculate_from_alcohol_ml(alcohol_ml=alcohol_ml, density_diff=density_diff)


def calculate_from_alcohol_ml(alcohol_ml: AlcoholMililiters, density_diff: float) -> WaterGrams:
    """Calculate how much water (in grams) is needed for the given amount of alcohol."""
    total_alcohol_ml: Mililiters = alcohol_ml / density_diff

    water_ml: WaterMililiters = total_alcohol_ml * (1 - density_diff)

    return WaterConverter.convert_volume_to_mass(volume=water_ml)


def calculate_from_water_grams(water_grams: WaterGrams, density_diff: float) -> AlcoholGrams:
    """Calculate how much alcohol (in grams) is needed for the given amount of water.

    Raises:
        ValueError: if the amount of water is zero.
    """
    if not water_grams:
        raise ValueError("The amount of water must be greater than 0")

    water_ml: WaterMililiters = water_grams  # because the density of water is 1 g/ml

    total_alcohol_70_in_ml: Mililiters = water_ml / (1 - density_diff)

    alcohol_ml: AlcoholMililiters = total_alcohol_70_in_ml - water_ml

    return AlcoholConverter.convert_volume_to_mass(volume=alcohol_ml)


def calculate_from_water_ml(water_ml: WaterMililiters, density_diff: float) -> AlcoholGrams:
    """Calculate how much alcohol (in grams) is needed for the given amount of water."""
    return calculate_from_water_grams(water_grams=water_ml, density_diff=density_diff)


def calculate_total_volume(final_70_alcohol_in_ml: Mililiters) -> tuple[AlcoholMililiters, WaterMililiters]:
    """Calculate the needed amount of alcohol and water to achieve a specific volume in ml.

    Args:
        final_70_alcohol_in_ml: the total amount of 70% alcohol in ml.

    Returns:
        A tuple with the amount of alcohol and water in ml.
    """
    alcohol_ml = dilution_formula_from_final_to_initial(ml_alcohol_70=final_70_alcohol_in_ml, density_diff=DENSITY_DIFF)
    water_ml = final_70_alcohol_in_ml - alcohol_ml

    return alcohol_ml, water_ml


def calculate_total_volume_in_grams(final_70_alcohol_in_ml: Mililiters) -> tuple[AlcoholGrams, WaterGrams]:
    """Calculate the needed amount of alcohol and water in grams for a specific volume in ml.

    Args:
        final_70_alcohol_in_ml: the total amount of 70% alcohol in ml.

    Returns:
        A tuple with the amount of alcohol and water in grams.
    """
    alcohol_ml, water_ml = calculate_total_volume(final_70_alcohol_in_ml=final_70_alcohol_in_ml)

    alcohol_grams: AlcoholGrams = AlcoholConverter.convert_volume_to_mass(volume=alcohol_ml)
    water_grams: WaterGrams = WaterConverter.convert_volume_to_mass(volume=water_ml)

    return alcohol_grams, water_grams
