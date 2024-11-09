from typing import TypeAlias

from pydantic import BaseModel

Grams: TypeAlias = float
Mililiters: TypeAlias = float

AlcoholMililiters: TypeAlias = Mililiters
AlcoholGrams: TypeAlias = Grams

WaterMililiters: TypeAlias = Mililiters
WaterGrams: TypeAlias = Grams


class Results(BaseModel):
    alcohol_ml: AlcoholMililiters
    alcohol_grams: AlcoholGrams
    water_mass: WaterGrams
    water_ml: WaterMililiters
