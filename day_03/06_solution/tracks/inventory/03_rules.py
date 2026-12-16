from abc import ABC, abstractmethod


class InsufficientStockError(ValueError):
    pass


class Product(ABC):
    def __init__(self, product_code, name, stock=0):
        if not product_code.isalnum():
            raise ValueError("Product code must use only letters and digits")
        if stock < 0:
            raise ValueError("Stock cannot be negative")

        self.product_code = product_code
        self.name = ""
        self.rename(name)
        self._stock = stock

    @property
    def stock(self):
        return self._stock

    def rename(self, new_name):
        if not new_name.strip():
            raise ValueError("Name cannot be empty")

        self.name = new_name.strip()

    def restock(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        self._stock += quantity

    def sell(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if quantity > self._stock:
            raise InsufficientStockError(f"Only {self._stock} in stock")

        self._stock -= quantity

    @abstractmethod
    def calculate_delivery_fee(self, quantity):
        pass

    def __str__(self):
        return f"{self.product_code} {self.name} ({self._stock})"


class PhysicalProduct(Product):
    def __init__(self, product_code, name, stock=0, weight=1.0):
        super().__init__(product_code, name, stock)
        self.weight = weight

    def calculate_delivery_fee(self, quantity):
        return 50 + 20 * self.weight * quantity


class DigitalProduct(Product):
    def calculate_delivery_fee(self, quantity):
        return 0


keyboard = PhysicalProduct("P001", "Keyboard", 10, weight=1.2)

try:
    keyboard.sell(99)
except InsufficientStockError as error:
    print("Sell failed:", error)

print(keyboard)
