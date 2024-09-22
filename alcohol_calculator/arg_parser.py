import argparse


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Calculate how much grams of alcohol or water are needed to take a concentration of 96% alcohol and make it 70% alcohol."
    )
    parser.add_argument("--alcohol_mass", type=float, help="Mass of alcohol in grams")
    parser.add_argument("--water_mass", type=float, help="Mass of water in grams")
    parser.add_argument("--total_volume", type=float, help="Total volume in ml")
    args = parser.parse_args()

    if args.total_volume and (args.alcohol_mass or args.water_mass):
        raise ValueError("Please provide either alcohol_mass/water_mass or total_volume, not both")

    if args.alcohol_mass and args.water_mass:
        raise ValueError("Please provide either alcohol_mass or water_mass, not both")

    if not args.alcohol_mass and not args.water_mass and not args.total_volume:
        raise ValueError("Please provide either alcohol_mass, water_mass or total_volume")

    return args
