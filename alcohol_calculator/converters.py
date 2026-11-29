"""Convert between mass and volume for liquids with a known density."""

from alcohol_calculator.custom_types import Grams, Mililiters

ALCOHOL_DENSITY: float = 0.8  # g/ml
WATER_DENSITY: float = 1.0  # g/ml


class Converter:
    """Class to convert mass to volume and volume to mass."""

    def __init__(self, density: float) -> None:
        """Store the density (in g/ml) used for the conversions."""
        self.density = density

    def convert_mass_to_volume(self, mass: Grams | None) -> Mililiters:
        """Convert the mass of liquid to volume in ml.

        Args:
            mass: the amount of liquid in grams.

        Returns:
            The volume of liquid in ml.

        Raises:
            ValueError: if the density is zero or the mass is None.
        """
        if self.density == 0:
            raise ValueError("Density cannot be zero")

        if mass is None:
            raise ValueError("The mass should not be None")

        return mass / self.density

    def convert_volume_to_mass(self, volume: Mililiters) -> Grams:
        """Convert the volume of liquid to mass in grams.

        Args:
            volume: the amount of liquid in ml.

        Returns:
            The mass of liquid in grams.
        """
        return volume * self.density


AlcoholConverter = Converter(density=ALCOHOL_DENSITY)
WaterConverter = Converter(density=WATER_DENSITY)
