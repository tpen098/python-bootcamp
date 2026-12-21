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


class Inventory:
    def __init__(self):
        self.items = []

    def add(self, product):
        if self.find(product.product_code) is not None:
            raise ValueError("Product already exists")

        self.items.append(product)

    def find(self, code):
        for product in self.items:
            if product.product_code == code:
                return product

        return None

    def remove(self, code):
        product = self.find(code)

        if product is None:
            raise ValueError("Product not found")

        if product.stock > 0:
            raise ValueError("Sell the remaining stock first")

        self.items.remove(product)


def create_sample_inventory():
    inventory = Inventory()
    inventory.add(PhysicalProduct("P001", "Keyboard", 10, weight=1.2))
    inventory.add(PhysicalProduct("P002", "Mouse", 25, weight=0.3))
    inventory.add(DigitalProduct("P003", "Font Pack", 0))
    return inventory


inventory = create_sample_inventory()
inventory.find("P001").sell(3)
inventory.remove("P003")

try:
    inventory.add(DigitalProduct("P001", "Copy"))
except ValueError as error:
    print("Add failed:", error)

for product in inventory.items:
    print(product)
