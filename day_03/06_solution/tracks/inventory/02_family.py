class Product:
    def __init__(self, product_code, name, stock=0):
        self.product_code = product_code
        self.name = name
        self.stock = stock

    def restock(self, quantity):
        self.stock += quantity

    def sell(self, quantity):
        self.stock -= quantity

    def rename(self, new_name):
        if not new_name.strip():
            raise ValueError("Name cannot be empty")

        self.name = new_name.strip()

    def calculate_delivery_fee(self, quantity):
        raise NotImplementedError()

    def __str__(self):
        return f"{self.product_code} {self.name} ({self.stock})"


class PhysicalProduct(Product):
    def __init__(self, product_code, name, stock=0, weight=1.0):
        super().__init__(product_code, name, stock)
        self.weight = weight

    def calculate_delivery_fee(self, quantity):
        return 50 + 20 * self.weight * quantity


class DigitalProduct(Product):
    def calculate_delivery_fee(self, quantity):
        return 0


products = [
    PhysicalProduct("P001", "Keyboard", 10, weight=1.2),
    PhysicalProduct("P002", "Mouse", 25, weight=0.3),
    DigitalProduct("P003", "Font Pack"),
]

for product in products:
    print(product, product.calculate_delivery_fee(2))
