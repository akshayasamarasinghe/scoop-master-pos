from abc import ABC, abstractmethod
from enum import Enum
from typing import Dict

class Flavor(Enum):
    VANILLA = "Vanilla"
    CHOCOLATE = "Chocolate"
    STRAWBERRY = "Strawberry"
    MANGO = "Mango"

class Beverage(ABC):
    def __init__(self, flavor: Flavor, scoops: int = 1):
        self.flavor = flavor
        self.scoops = scoops
        self.base_prices = {
            Flavor.VANILLA: 350.00,
            Flavor.CHOCOLATE: 350.00,
            Flavor.STRAWBERRY: 375.00,
            Flavor.MANGO: 400.00
        }

    def get_description(self):
        return f"{self.flavor.value} Ice Cream ({self.scoops} scoop{'s' if self.scoops > 1 else ''})"

    def cost(self):
        return self.base_prices[self.flavor] * self.scoops

    def get_flavor(self):
        return self.flavor

    def get_scoops(self):
        return self.scoops