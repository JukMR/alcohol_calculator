"""Domain specific type aliases and result models."""

from pydantic import BaseModel

type Grams = float
type Mililiters = float

type AlcoholMililiters = Mililiters
type AlcoholGrams = Grams

type WaterMililiters = Mililiters
type WaterGrams = Grams


class Results(BaseModel):
    """Amounts of alcohol and water needed for a dilution."""

    alcohol_ml: AlcoholMililiters
    alcohol_grams: AlcoholGrams
    water_mass: WaterGrams
    water_ml: WaterMililiters
