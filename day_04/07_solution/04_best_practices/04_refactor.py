class StockItem:
    """An item on the shelf and how many are left."""

    def __init__(self, name: str, quantity: int) -> None:
        self.name = name
        self.quantity = quantity

    def add(self, amount: int) -> None:
        self.quantity += amount

    def remove(self, amount: int) -> None:
        if amount > self.quantity:
            raise ValueError("Not enough stock")

        self.quantity -= amount

    def describe(self) -> str:
        return f"{self.name}: {self.quantity} left"


mouse = StockItem("Mouse", 25)
mouse.add(3)
mouse.remove(5)
print(mouse.describe())
