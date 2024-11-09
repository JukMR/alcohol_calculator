from alcohol_calculator.alcohol_convert_const import DENSITY_DIFF
from alcohol_calculator.converters import AlcoholConverter, WaterConverter
from alcohol_calculator.custom_types import (
    AlcoholGrams,
    AlcoholMililiters,
    Grams,
    Mililiters,
    Results,
    WaterGrams,
    WaterMililiters,
)


def dilution_formula_from_final_to_initial(ml_alcohol_70: Mililiters, density_diff: float) -> Mililiters:
    """Calculate how much alcohol of 96 percent is needed to obtain the `desired_volume_in_ml` of 70 percent alcohol.

    Args:
        desired_volume_in_ml (float): the desired volume in ml

    Returns:
        float: the needed amount of 96% alcohol to make the desired_volume in ml
    """

    result: float = ml_alcohol_70 * density_diff

    alcohol_96_ml: AlcoholMililiters = result

    return alcohol_96_ml


def alcohol_70_percent_to_grams(volume: Mililiters) -> Grams:
    """Convert the volume of 70% alcohol to grams

    Args:
        volume (float): the volume of 70% alcohol in ml

    Returns:
        float: the mass of 70% alcohol in grams
    """

    water_amount_grams: Grams = Grams(volume * 0.3 * 1)  # 30% of water and a density of 1 g/ml
    alcohol_amount_grams: Grams = Grams(volume * 0.7 * 0.8)  # 70% of alcohol and a density of 0.8 g/ml

    return water_amount_grams + alcohol_amount_grams


def calculate_from_alcohol_grams(alcohol_grams: AlcoholGrams, density_diff: float) -> WaterGrams:
    """Calculate how much g of water are needed"""

    alcohol_ml = AlcoholConverter.convert_mass_to_volume(mass=alcohol_grams)
    total_alcohol_ml: Mililiters = alcohol_ml / density_diff

    water_ml: WaterMililiters = total_alcohol_ml * (1 - density_diff)
    water_g: WaterGrams = WaterConverter.convert_volume_to_mass(volume=water_ml)

    return water_g


def calculate_from_alcohol_ml(alcohol_ml: AlcoholMililiters, density_diff: float) -> WaterGrams:
    """Calculate how much g of water are needed"""

    total_alcohol_ml: Mililiters = alcohol_ml / density_diff

    water_ml: WaterMililiters = total_alcohol_ml * (1 - density_diff)
    water_g: WaterGrams = WaterConverter.convert_volume_to_mass(volume=water_ml)

    return water_g


def calculate_from_water_grams(water_grams: WaterGrams, density_diff: float) -> AlcoholGrams:
    """Calculate how much g of alcohol are needed from the given amount of water"""

    if not water_grams:
        raise ValueError("The amount of water must be greater than 0")

    water_ml: WaterMililiters = water_grams  # because the density of water is 1 g/ml

    total_alcohol_70_in_ml: Mililiters = water_ml / (1 - density_diff)

    alcohol_ml: AlcoholMililiters = total_alcohol_70_in_ml - water_ml

    return AlcoholConverter.convert_volume_to_mass(volume=alcohol_ml)


def calculate_from_water_ml(water_ml: WaterMililiters, density_diff: float) -> AlcoholGrams:
    """Calculate how much g of alcohol are needed from the given amount of water"""
    return calculate_from_water_grams(water_grams=water_ml, density_diff=density_diff)


def calculate_total_volume(final_70_alcohol_in_ml: Mililiters) -> tuple[AlcoholMililiters, WaterMililiters]:
    """Calculate the needed amount of alcohol and water to achive the specific amount in ml

    Args:
        total_amount_in_ml (float): the total amount in ml

    Returns:
        tuple[float, float]: tuple containing the amount of alcohol and water in ml
    """

    alcohol_ml: float = dilution_formula_from_final_to_initial(
        ml_alcohol_70=final_70_alcohol_in_ml, density_diff=DENSITY_DIFF
    )
    water_ml: float = final_70_alcohol_in_ml - alcohol_ml

    return alcohol_ml, water_ml


def calculate_total_volume_in_grams(final_70_alcohol_in_ml: Mililiters) -> tuple[AlcoholGrams, WaterGrams]:
    """Calculate the needed amount of alcohol and water to achive the specific amount in ml

    Args:
        total_amount_in_ml (float): the total amount in ml
    Returns:
        tuple[float, float]: tuple containing the amount of alcohol and water in ml
    """

    alcohol_ml: AlcoholMililiters
    water_ml: WaterMililiters

    alcohol_ml, water_ml = calculate_total_volume(final_70_alcohol_in_ml=final_70_alcohol_in_ml)

    alcohol_grams: AlcoholGrams = AlcoholConverter.convert_volume_to_mass(volume=alcohol_ml)
    water_grams: WaterGrams = WaterConverter.convert_volume_to_mass(volume=water_ml)

    return alcohol_grams, water_grams


def round_method(value: float, ndigits: int = 2) -> float:
    # return round(value, ndigits=ndigits)
    return value


def print_message(result: Results) -> None:
    """Print the message with the amount of alcohol and water needed"""

    alcohol_g: AlcoholGrams = result.alcohol_grams
    alcohol_ml: AlcoholMililiters = result.alcohol_ml
    water_g: WaterGrams = result.water_mass
    water_ml: WaterMililiters = result.water_ml

    print(f"Alcohol 96% needed: {round_method(alcohol_g)} g, {round_method(alcohol_ml)} ml")
    print(f"Water needed: {round_method(water_g)} g, {round_method(water_ml)} ml")
    print(f"Total is going to be: {round_method(alcohol_g + water_g)} g, {round_method(alcohol_ml + water_ml)} ml")
