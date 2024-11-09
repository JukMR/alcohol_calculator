"""This script looks on how much grams of alcohol or water are needed to take a concentration of 96% alcohol and make it 70% alcohol."""  # pylint: disable=line-too-long

import argparse
from typing import Final

from alcohol_calculator.alcohol_convert_const import DENSITY_DIFF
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
    Grams,
    Mililiters,
    Results,
    WaterGrams,
    WaterMililiters,
)


class Parser:
    @staticmethod
    def _handle_total_volume(total_volume: Mililiters) -> Results:
        alcohol_ml, water_ml = calculate_total_volume(final_70_alcohol_in_ml=total_volume)
        alcohol_grams, water_mass = calculate_total_volume_in_grams(final_70_alcohol_in_ml=total_volume)

        return Results(alcohol_ml=alcohol_ml, alcohol_grams=alcohol_grams, water_ml=water_ml, water_mass=water_mass)

    @staticmethod
    def _handle_total_grams(total_grams: Grams) -> Results:
        magic_constant: Final[float] = 0.3170731707317073  # this is the percentage of water in 70% alcohol
        water_grams = total_grams * magic_constant
        alcohol_grams = total_grams - water_grams
        water_ml = water_grams
        alcohol_ml = AlcoholConverter.convert_mass_to_volume(mass=alcohol_grams)

        return Results(alcohol_ml=alcohol_ml, alcohol_grams=alcohol_grams, water_ml=water_ml, water_mass=water_grams)

    @staticmethod
    def _handle_alcohol_mass(alcohol_mass: AlcoholGrams) -> Results:
        water_mass = calculate_from_alcohol_grams(alcohol_grams=alcohol_mass, density_diff=DENSITY_DIFF)
        water_ml = WaterConverter.convert_mass_to_volume(mass=water_mass)
        alcohol_ml = AlcoholConverter.convert_mass_to_volume(mass=alcohol_mass)

        return Results(alcohol_ml=alcohol_ml, alcohol_grams=alcohol_mass, water_ml=water_ml, water_mass=water_mass)

    @staticmethod
    def _handle_alcohol_ml(alcohol_ml: AlcoholMililiters) -> Results:
        water_mass = calculate_from_alcohol_ml(alcohol_ml=alcohol_ml, density_diff=DENSITY_DIFF)
        water_ml = WaterConverter.convert_mass_to_volume(mass=water_mass)
        alcohol_grams = AlcoholConverter.convert_volume_to_mass(volume=alcohol_ml)

        return Results(alcohol_ml=alcohol_ml, alcohol_grams=alcohol_grams, water_ml=water_ml, water_mass=water_mass)

    @staticmethod
    def _handle_water(water_value: WaterGrams | WaterMililiters) -> Results:
        water_mass = water_value  # this can be done because water density is 1

        alcohol_grams = calculate_from_water_grams(water_grams=water_mass, density_diff=DENSITY_DIFF)
        alcohol_ml = AlcoholConverter.convert_mass_to_volume(mass=alcohol_grams)

        return Results(alcohol_ml=alcohol_ml, alcohol_grams=alcohol_grams, water_ml=water_value, water_mass=water_mass)

    def parse_args(self, args: argparse.Namespace) -> None:
        result: Results
        if args.total_volume:
            result = self._handle_total_volume(total_volume=args.total_volume)

        elif args.total_mass:
            result = self._handle_total_grams(total_grams=args.total_mass)

        elif args.alcohol_mass:
            result = self._handle_alcohol_mass(alcohol_mass=args.alcohol_mass)

        elif args.alcohol_ml:
            result = self._handle_alcohol_ml(alcohol_ml=args.alcohol_ml)

        elif args.water_mass:
            result = self._handle_water(water_value=args.water_mass)

        elif args.water_ml:
            result = self._handle_water(water_value=args.water_ml)

        else:
            raise ValueError("No arguments were provided")

        print_message(result=result)


def main() -> None:
    """Main function to run the script"""

    args: argparse.Namespace = parse_args()

    Parser().parse_args(args=args)


if __name__ == "__main__":
    main()
