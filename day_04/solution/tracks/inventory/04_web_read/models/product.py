"""Products, their stock, and their delivery fees."""

from abc import ABC, abstractmethod
from datetime import datetime

from models.exceptions import InsufficientStockError


class Product(ABC):
    """A product with a fixed code, a name, and protected stock."""

    def __init__(self, product_code: str, name: str, stock: int = 0) -> None:
        if not product_code.isalnum():
            raise ValueError("Product code must use only letters and digits")
        if stock < 0:
            raise ValueError("Stock cannot be negative")

        self.product_code = product_code
        self.name = ""
        self.rename(name)
        self._stock = stock
        self.history = []

    @property
    def stock(self) -> int:
        return self._stock

    def record(self, action: str) -> None:
        """Add a timestamped line to the history."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append(f"{timestamp} {action}")

    def rename(self, new_name: str) -> None:
        """Change the name. The code never changes."""
        if not new_name.strip():
            raise ValueError("Name cannot be empty")

        self.name = new_name.strip()

    def restock(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        self._stock += quantity
        self.record(f"Restocked {quantity}")

    def sell(self, quantity: int) -> None:
        """Remove sold units, or raise InsufficientStockError if stock is short."""
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if quantity > self._stock:
            raise InsufficientStockError(f"Only {self._stock} in stock")

        self._stock -= quantity
        self.record(f"Sold {quantity}")

    @abstractmethod
    def calculate_delivery_fee(self, quantity: int) -> float:
        """Return the delivery fee for a number of units."""
        pass

    def __str__(self) -> str:
        return f"{self.product_code} {self.name} ({self._stock})"


class PhysicalProduct(Product):
    """A shipped product whose delivery fee depends on weight and quantity."""

    def __init__(self, product_code: str, name: str, stock: int = 0, weight: float = 1.0) -> None:
        super().__init__(product_code, name, stock)
        self.weight = weight

    def calculate_delivery_fee(self, quantity: int) -> float:
        return 50 + 20 * self.weight * quantity


class DigitalProduct(Product):
    """A product delivered for free."""

    def calculate_delivery_fee(self, quantity: int) -> float:
        return 0
