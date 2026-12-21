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

    def __str__(self):
        return f"{self.product_code} {self.name} ({self.stock})"


keyboard = Product("P001", "Keyboard", 10)
mouse = Product("P002", "Mouse", 25)

keyboard.sell(3)
keyboard.restock(5)
keyboard.rename("Mech Keyboard")

print(keyboard)
print(mouse)
