from models.product import DigitalProduct, PhysicalProduct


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
