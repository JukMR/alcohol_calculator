import argparse


def parse_args() -> argparse.Namespace:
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

    return args
