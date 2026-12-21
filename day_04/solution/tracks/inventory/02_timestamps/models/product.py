from abc import ABC, abstractmethod
from datetime import datetime

from models.exceptions import InsufficientStockError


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
        self.history = []

    @property
    def stock(self):
        return self._stock

    def record(self, action):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append(f"{timestamp} {action}")

    def rename(self, new_name):
        if not new_name.strip():
            raise ValueError("Name cannot be empty")

        self.name = new_name.strip()

    def restock(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        self._stock += quantity
        self.record(f"Restocked {quantity}")

    def sell(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if quantity > self._stock:
            raise InsufficientStockError(f"Only {self._stock} in stock")

        self._stock -= quantity
        self.record(f"Sold {quantity}")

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
