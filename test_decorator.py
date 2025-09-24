from models.beverage import Vanilla, Chocolate, Strawberry, Mango
from models.decorators import ChocoChips, Sprinkles, Nuts, Fruits, Cookies, Brownies, Fudge

def test_decorator_pattern():
    print("Testing ScoopMaster Decorator Pattern Implementation")
    print("=" * 55)

    vanilla = Vanilla(2)
    print(f"Base order: {vanilla.get_description()}")
    print(f"Cost: ${vanilla.cost():.2f}")
    print()

    vanilla_with_choco = ChocoChips(vanilla)
    print(f"With Choco Chips: {vanilla_with_choco.get_description()}")
    print(f"Cost: ${vanilla_with_choco.cost():.2f}")
    print()

    vanilla_with_choco_sprinkles = Sprinkles(vanilla_with_choco)
    print(f"With Sprinkles: {vanilla_with_choco_sprinkles.get_description()}")
    print(f"Cost: ${vanilla_with_choco_sprinkles.cost():.2f}")
    print()

    full_order = Cookies(vanilla_with_choco_sprinkles)
    print(f"Final order: {full_order.get_description()}")
    print(f"Total cost: ${full_order.cost():.2f}")
    print()

    print("Complex order test:")
    mango = Mango(3)
    complex_order = Fudge(Brownies(Nuts(Fruits(mango))))
    print(f"Order: {complex_order.get_description()}")
    print(f"Cost: ${complex_order.cost():.2f}")

if __name__ == "__main__":
    test_decorator_pattern()