from models.beverage import Beverage
from abc import abstractmethod

class CondimentDecorator(Beverage):
    def __init__(self, beverage):
        self.beverage = beverage

    @abstractmethod
    def get_description(self):
        pass

class ChocoChips(CondimentDecorator):
    def __init__(self, beverage):
        super().__init__(beverage)
        self.price = 75.00

    def get_description(self):
        return self.beverage.get_description() + ", Choco Chips"

    def cost(self):
        return self.beverage.cost() + self.price

class Sprinkles(CondimentDecorator):
    def __init__(self, beverage):
        super().__init__(beverage)
        self.price = 50.00

    def get_description(self):
        return self.beverage.get_description() + ", Sprinkles"

    def cost(self):
        return self.beverage.cost() + self.price

class Nuts(CondimentDecorator):
    def __init__(self, beverage):
        super().__init__(beverage)
        self.price = 100.00

    def get_description(self):
        return self.beverage.get_description() + ", Nuts"

    def cost(self):
        return self.beverage.cost() + self.price

class Fruits(CondimentDecorator):
    def __init__(self, beverage):
        super().__init__(beverage)
        self.price = 125.00

    def get_description(self):
        return self.beverage.get_description() + ", Fruits"

    def cost(self):
        return self.beverage.cost() + self.price

class Cookies(CondimentDecorator):
    def __init__(self, beverage):
        super().__init__(beverage)
        self.price = 150.00

    def get_description(self):
        return self.beverage.get_description() + ", Cookies"

    def cost(self):
        return self.beverage.cost() + self.price

class Brownies(CondimentDecorator):
    def __init__(self, beverage):
        super().__init__(beverage)
        self.price = 175.00

    def get_description(self):
        return self.beverage.get_description() + ", Brownies"

    def cost(self):
        return self.beverage.cost() + self.price

class Fudge(CondimentDecorator):
    def __init__(self, beverage):
        super().__init__(beverage)
        self.price = 125.00

    def get_description(self):
        return self.beverage.get_description() + ", Fudge"

    def cost(self):
        return self.beverage.cost() + self.price