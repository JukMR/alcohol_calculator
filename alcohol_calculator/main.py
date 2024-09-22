"""This script looks on how much grams of alcohol or water are needed to take a concentration of 96% alcohol and make it 70% alcohol."""

import argparse

from alcohol_calculator.converters import AlcoholConverter, WaterConverter
from alcohol_calculator.types import AlcoholGrams, AlcoholMililiters, Grams, Mililiters, WaterGrams, WaterMililiters


def dilution_formula(final_volume_in_ml: Mililiters) -> Mililiters:
    """Calculate how much alcohol of 96 percent is needed to obtain the `desired_volume_in_ml` of 70 percent alcohol.

    Args:
        desired_volume_in_ml (float): the desired volume in ml

    Returns:
        float: the needed amount of 96% alcohol to make the desired_volume in ml
    """

    alcohol_percentage_target: int = 70
    alcohol_percentage_initial: int = 96

    result: float = (final_volume_in_ml * alcohol_percentage_target) / alcohol_percentage_initial
    return round(result, ndigits=2)


def alcohol_70_percent_to_grams(volume: Mililiters) -> Grams:
    """Convert the volume of 70% alcohol to grams

    Args:
        volume (float): the volume of 70% alcohol in ml

    Returns:
        float: the mass of 70% alcohol in grams
    """

    water_amount_grams: float = volume * 0.3 * 1  # 30% of water and a density of 1 g/ml
    alcohol_amount_grams: float = volume * 0.7 * 0.8  # 70% of alcohol and a density of 0.8 g/ml

    return water_amount_grams + alcohol_amount_grams


def calculate_from_alcohol_grams(alcohol_grams: AlcoholGrams) -> WaterGrams:
    """Calculate how much g of water are needed"""

    alcohol_ml = AlcoholConverter.convert_mass_to_volume(mass=alcohol_grams)
    density_diff: float = 70 / 96
    total_alcohol_ml: Mililiters = alcohol_ml / density_diff

    water_ml: WaterMililiters = total_alcohol_ml * (1 - density_diff)
    water_g: WaterGrams = WaterConverter.convert_volume_to_mass(volume=water_ml)

    return water_g


def calculate_from_water_grams(water_grams: WaterGrams) -> AlcoholGrams:
    """Calculate how much g of alcohol are needed from the given amount of water"""

    water_ml: WaterMililiters = water_grams  # because the density of water is 1 g/ml

    density_diff: float = 70 / 96

    total_alcohol_70_in_ml: Mililiters = water_ml / (1 - density_diff)

    alcohol_ml: AlcoholMililiters = total_alcohol_70_in_ml - water_ml

    return AlcoholConverter.convert_volume_to_mass(volume=alcohol_ml)


def calculate_total_volume(final_70_alcohol_in_ml: Mililiters) -> tuple[AlcoholMililiters, WaterMililiters]:
    """Calculate the needed amount of alcohol and water to achive the specific amount in ml

    Args:
        total_amount_in_ml (float): the total amount in ml

    Returns:
        tuple[float, float]: tuple containing the amount of alcohol and water in ml
    """

    alcohol_ml: float = dilution_formula(final_70_alcohol_in_ml)
    water_ml: float = final_70_alcohol_in_ml - alcohol_ml

    alcohol_ml = round(alcohol_ml, ndigits=2)
    water_ml = round(water_ml, ndigits=2)

    return alcohol_ml, water_ml


def calculate_total_volume_2(final_70_alcohol_in_ml: Mililiters) -> tuple[AlcoholMililiters, WaterMililiters]:
    """Calculate the needed amount of alcohol and water to achive the specific amount in ml

    Args:
        total_amount_in_ml (float): the total amount in ml

    Returns:
        tuple[float, float]: tuple containing the amount of alcohol and water in ml
    """

    density_diff: float = 70 / 96

    alcohol_ml: AlcoholMililiters = final_70_alcohol_in_ml * density_diff
    water_ml: WaterMililiters = final_70_alcohol_in_ml - alcohol_ml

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


def main() -> None:
    """Main function to run the script"""
    parser = argparse.ArgumentParser(
        description="Calculate how much grams of alcohol or water are needed to take a concentration of 96% alcohol and make it 70% alcohol."
    )
    parser.add_argument("--alcohol_mass", type=float, help="Mass of alcohol in grams")
    parser.add_argument("--water_mass", type=float, help="Mass of water in grams")
    args = parser.parse_args()

    if args.alcohol_mass and args.water_mass:
        raise ValueError("Please provide either alcohol_mass or water_mass, not both")

    if not args.alcohol_mass and not args.water_mass:
        raise ValueError("Please provide either alcohol_mass or water_mass")

    if args.alcohol_mass:
        water_mass: float = calculate_from_alcohol_grams(args.alcohol_mass)
        print("Water mass needed:", water_mass)
    else:
        alcohol_mass: float = calculate_from_water_grams(args.water_mass)
        print("Alcohol mass needed:", alcohol_mass)


if __name__ == "__main__":
    main()
