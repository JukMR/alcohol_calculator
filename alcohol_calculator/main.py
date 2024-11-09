"""This script looks on how much grams of alcohol or water are needed to take a concentration of 96% alcohol and make it 70% alcohol."""  # pylint: disable=line-too-long

import argparse

from alcohol_calculator.alcohol_convert_const import density_diff
from alcohol_calculator.arg_parser import parse_args
from alcohol_calculator.calculation_functions import (
    calculate_from_alcohol_grams,
    calculate_from_alcohol_ml,
    calculate_from_water_grams,
    calculate_total_volume,
    calculate_total_volume_in_grams,
    print_message,
)
from alcohol_calculator.converters import AlcoholConverter, WaterConverter
from alcohol_calculator.custom_types import (
    AlcoholGrams,
    AlcoholMililiters,
    WaterGrams,
    WaterMililiters,
)


def main() -> None:
    """Main function to run the script"""

    args: argparse.Namespace = parse_args()

    alcohol_ml: AlcoholMililiters
    alcohol_grams: AlcoholGrams
    water_mass: WaterGrams
    water_ml: WaterMililiters

    if args.total_volume:
        alcohol_ml, water_ml = calculate_total_volume(final_70_alcohol_in_ml=args.total_volume)
        alcohol_grams, water_mass = calculate_total_volume_in_grams(final_70_alcohol_in_ml=args.total_volume)

    elif args.total_mass:
        raise NotImplementedError("This feature is not implemented yet")

    elif args.alcohol_mass:
        water_mass = calculate_from_alcohol_grams(alcohol_grams=args.alcohol_mass, density_diff=density_diff)
        water_ml = WaterConverter.convert_mass_to_volume(mass=water_mass)
        alcohol_ml = AlcoholConverter.convert_mass_to_volume(mass=args.alcohol_mass)
        alcohol_grams = args.alcohol_mass

    elif args.alcohol_ml:
        water_mass = calculate_from_alcohol_ml(alcohol_ml=args.alcohol_ml, density_diff=density_diff)
        water_ml = WaterConverter.convert_mass_to_volume(mass=water_mass)
        alcohol_ml = args.alcohol_ml
        alcohol_grams = AlcoholConverter.convert_volume_to_mass(volume=args.alcohol_ml)

    elif args.water_mass or args.water_ml:
        water_mass = args.water_mass or WaterConverter.convert_volume_to_mass(volume=args.water_ml)
        water_ml = args.water_ml or WaterConverter.convert_mass_to_volume(mass=args.water_mass)
        alcohol_grams = calculate_from_water_grams(water_grams=water_mass, density_diff=density_diff)
        alcohol_ml = AlcoholConverter.convert_mass_to_volume(mass=alcohol_grams)

    else:
        raise ValueError("No arguments were provided")

    print_message(alcohol_ml=alcohol_ml, alcohol_g=alcohol_grams, water_ml=water_ml, water_g=water_mass)


if __name__ == "__main__":
    main()
