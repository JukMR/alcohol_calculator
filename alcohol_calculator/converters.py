from alcohol_calculator.custom_types import Grams, Mililiters

alcohol_density: float = 0.8  # g/ml
water_density: float = 1  # g/ml


class Converter:
    """Class to convert mass to volume and volume to mass"""

    def __init__(self, density: Grams) -> None:
        self.density = density

    def convert_mass_to_volume(self, mass: Grams) -> Grams:
        """Convert the mass of liquid to volume in ml

        Args:
            liquid_mass (float): the amount of liquid in grams

        Returns:
            float: the volume of liquid in ml
        """
        if self.density == 0:
            raise ValueError("Density cannot be zero")

        if mass is None:
            raise ValueError("The mass should not be None")

        return round(mass / self.density, ndigits=2)

    def convert_volume_to_mass(self, volume: Mililiters) -> Mililiters:
        """Convert the volume of liquid to mass in grams

        Args:
            liquid_volume (float): the volume of liquid in ml

        Returns:
            float: the mass of liquid in grams
        """

        return round(volume * self.density, ndigits=2)


AlcoholConverter = Converter(density=alcohol_density)
WaterConverter = Converter(density=water_density)
