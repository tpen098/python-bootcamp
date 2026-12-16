"""The inventory that keeps every product."""

from models.product import DigitalProduct, PhysicalProduct, Product


class Inventory:
    """Keeps products by code and checks the rules for adding and removing them."""

    def __init__(self) -> None:
        self.items = []

    def add(self, product: Product) -> None:
        if self.find(product.product_code) is not None:
            raise ValueError("Product already exists")

        self.items.append(product)

    def find(self, code: str) -> Product | None:
        """Return the product with this code, or None."""
        for product in self.items:
            if product.product_code == code:
                return product

        return None

    def remove(self, code: str) -> None:
        """Remove a product that has no stock left."""
        product = self.find(code)

        if product is None:
            raise ValueError("Product not found")

        if product.stock > 0:
            raise ValueError("Sell the remaining stock first")

        self.items.remove(product)


def create_sample_inventory() -> Inventory:
    inventory = Inventory()
    inventory.add(PhysicalProduct("P001", "Keyboard", 10, weight=1.2))
    inventory.add(PhysicalProduct("P002", "Mouse", 25, weight=0.3))
    inventory.add(DigitalProduct("P003", "Font Pack", 0))
    return inventory
