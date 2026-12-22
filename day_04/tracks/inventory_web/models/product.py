"""Products, their stock, and their delivery fees."""

from abc import ABC, abstractmethod

from models.exceptions import InsufficientStockError, NegativeQuantityError


class Product(ABC):
    """A product with a code, a name, and the number in stock."""

    def __init__(self, product_code: str, name: str, stock: int = 0) -> None:
        if stock < 0:
            raise NegativeQuantityError("Stock cannot be negative")

        self.product_code = product_code
        self.name = name
        self._stock = stock

    @property
    def stock(self) -> int:
        return self._stock

    def restock(self, quantity: int) -> None:
        """Add items to the stock."""
        if quantity < 0:
            raise NegativeQuantityError("Quantity cannot be negative")

        self._stock += quantity

    def sell(self, quantity: int) -> None:
        """Remove sold items, or raise InsufficientStockError if there are too few."""
        if quantity < 0:
            raise NegativeQuantityError("Quantity cannot be negative")

        if quantity > self._stock:
            raise InsufficientStockError(f"Only {self._stock} in stock")

        self._stock -= quantity

    @abstractmethod
    def calculate_delivery_fee(self, quantity: int) -> float:
        """Return the delivery fee for a number of items."""
        pass

    def __str__(self) -> str:
        return f"{self.product_code} {self.name} ({self._stock})"


class PhysicalProduct(Product):
    """A product that ships, with a fee that grows with its weight."""

    def __init__(self, product_code: str, name: str, stock: int = 0, weight: float = 1.0) -> None:
        super().__init__(product_code, name, stock)
        self.weight = weight

    def calculate_delivery_fee(self, quantity: int) -> float:
        return 50 + 20 * self.weight * quantity


class DigitalProduct(Product):
    """A product sent as a download, with no delivery fee."""

    def calculate_delivery_fee(self, quantity: int) -> float:
        return 0
