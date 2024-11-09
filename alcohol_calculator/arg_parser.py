import argparse


def parse_args() -> argparse.Namespace:
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(
        description="Calculate how much grams of alcohol or water are needed to take a concentration of 96% alcohol and make it 70% alcohol."  # pylint: disable=line-too-long
    )

    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--alcohol_mass", type=float, help="Mass of alcohol in grams")
    group.add_argument("--alcohol_ml", type=float, help="Amount of alcohol in mililiters")

    group.add_argument("--water_mass", type=float, help="Mass of water in grams")
    group.add_argument("--water_ml", type=float, help="Amount of water in mililiters")

    group.add_argument("--total_volume", type=float, help="Total volume in ml")
    group.add_argument("--total_mass", type=float, help="Total mass in grams")

    args = parser.parse_args()

    return args
