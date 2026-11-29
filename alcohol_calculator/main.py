"""Calculate how much 96% alcohol and water are needed to obtain 70% alcohol."""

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

# Percentage of water (by mass) in the final 70% alcohol mixture.
WATER_MASS_FRACTION: Final[float] = 0.3170731707317073


class Handler:
    """Build a `Results` object from each supported kind of input."""

    @staticmethod
    def handle_total_volume(total_volume: Mililiters) -> Results:
        """Calculate the amounts needed to obtain `total_volume` ml of 70% alcohol."""
        alcohol_ml, water_ml = calculate_total_volume(final_70_alcohol_in_ml=total_volume)
        alcohol_grams, water_mass = calculate_total_volume_in_grams(final_70_alcohol_in_ml=total_volume)

        return Results(alcohol_ml=alcohol_ml, alcohol_grams=alcohol_grams, water_ml=water_ml, water_mass=water_mass)

    @staticmethod
    def handle_total_grams(total_grams: Grams) -> Results:
        """Calculate the amounts needed to obtain `total_grams` g of 70% alcohol."""
        water_grams = total_grams * WATER_MASS_FRACTION
        alcohol_grams = total_grams - water_grams
        water_ml = water_grams
        alcohol_ml = AlcoholConverter.convert_mass_to_volume(mass=alcohol_grams)

        return Results(alcohol_ml=alcohol_ml, alcohol_grams=alcohol_grams, water_ml=water_ml, water_mass=water_grams)

    @staticmethod
    def handle_alcohol_mass(alcohol_mass: AlcoholGrams) -> Results:
        """Calculate the amounts needed for the given mass of 96% alcohol."""
        water_mass = calculate_from_alcohol_grams(alcohol_grams=alcohol_mass, density_diff=DENSITY_DIFF)
        water_ml = WaterConverter.convert_mass_to_volume(mass=water_mass)
        alcohol_ml = AlcoholConverter.convert_mass_to_volume(mass=alcohol_mass)

        return Results(alcohol_ml=alcohol_ml, alcohol_grams=alcohol_mass, water_ml=water_ml, water_mass=water_mass)

    @staticmethod
    def handle_alcohol_ml(alcohol_ml: AlcoholMililiters) -> Results:
        """Calculate the amounts needed for the given volume of 96% alcohol."""
        water_mass = calculate_from_alcohol_ml(alcohol_ml=alcohol_ml, density_diff=DENSITY_DIFF)
        water_ml = WaterConverter.convert_mass_to_volume(mass=water_mass)
        alcohol_grams = AlcoholConverter.convert_volume_to_mass(volume=alcohol_ml)

        return Results(alcohol_ml=alcohol_ml, alcohol_grams=alcohol_grams, water_ml=water_ml, water_mass=water_mass)

    @staticmethod
    def handle_water(water_value: WaterGrams | WaterMililiters) -> Results:
        """Calculate the amounts needed for the given mass or volume of water."""
        water_mass = water_value  # this can be done because water density is 1

        alcohol_grams = calculate_from_water_grams(water_grams=water_mass, density_diff=DENSITY_DIFF)
        alcohol_ml = AlcoholConverter.convert_mass_to_volume(mass=alcohol_grams)

        return Results(alcohol_ml=alcohol_ml, alcohol_grams=alcohol_grams, water_ml=water_value, water_mass=water_mass)


class Parser:
    """Dispatch parsed command line arguments to the matching handler."""

    def parse_args(self, args: argparse.Namespace) -> None:
        """Handle the provided arguments and print the result.

        Raises:
            ValueError: if no calculation argument was provided.
        """
        result: Results
        if args.total_volume is not None:
            result = Handler.handle_total_volume(total_volume=args.total_volume)

        elif args.total_mass is not None:
            result = Handler.handle_total_grams(total_grams=args.total_mass)

        elif args.alcohol_mass is not None:
            result = Handler.handle_alcohol_mass(alcohol_mass=args.alcohol_mass)

        elif args.alcohol_ml is not None:
            result = Handler.handle_alcohol_ml(alcohol_ml=args.alcohol_ml)

        elif args.water_mass is not None:
            result = Handler.handle_water(water_value=args.water_mass)

        elif args.water_ml is not None:
            result = Handler.handle_water(water_value=args.water_ml)

        else:
            raise ValueError("No arguments were provided")

        self.print_message(result=result)

    def print_message(self, result: Results) -> None:
        """Print the message with the amount of alcohol and water needed."""
        alcohol_g: AlcoholGrams = result.alcohol_grams
        alcohol_ml: AlcoholMililiters = result.alcohol_ml
        water_g: WaterGrams = result.water_mass
        water_ml: WaterMililiters = result.water_ml

        total_grams = alcohol_g + water_g
        total_ml = alcohol_ml + water_ml

        print(f"🍺 Alcohol 96% needed: {round(alcohol_g, 2)} g, {round(alcohol_ml, 2)} ml")
        print(f"💧 Water needed: {round(water_g, 2)} g, {round(water_ml, 2)} ml")
        print(f"Total is going to be: {round(total_grams, 2)} g, {round(total_ml, 2)} ml")


def main() -> None:
    """Run the calculator from the command line."""
    args: argparse.Namespace = parse_args()

    Parser().parse_args(args=args)


if __name__ == "__main__":
    main()
