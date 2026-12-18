from guizero import App, Box, ListBox, PushButton, Text, TextBox


def read_quantity(text):
    if not text.strip().isdecimal():
        raise ValueError("Quantity must be a whole number")

    return int(text)


def action_button(master, text, command, grid, color="#2563eb"):
    button = PushButton(master, text=text, command=command, grid=grid, width=9)
    button.bg = color
    button.text_color = "white"
    return button


class InventoryApp:
    def __init__(self, inventory):
        self.inventory = inventory

        self.app = App(title="Inventory Manager", width=640, height=360, bg="#f8fafc")
        Text(
            self.app, text="Inventory Manager", size=18, bold=True,
            color="white", bg="#9a3412", width="fill", height=2,
        )
        Box(self.app, width="fill", height=12)

        body = Box(self.app, layout="grid")
        self.product_list = ListBox(
            body, items=[], command=self.show_selected,
            width=220, height=220, grid=[0, 0],
        )
        self.product_list.bg = "white"

        details = Box(body, grid=[1, 0], align="top")
        self.details_text = Text(details, text="Select a product", size=13)
        Box(details, width="fill", height=8)

        form = Box(details, layout="grid")
        Text(form, text="Quantity", grid=[0, 0])
        self.quantity_box = TextBox(form, width=10, grid=[1, 0])
        action_button(form, "Restock", self.restock, [2, 0])
        action_button(form, "Sell", self.sell, [3, 0])

        Text(form, text="New name", grid=[0, 1])
        self.name_box = TextBox(form, width=10, grid=[1, 1])
        action_button(form, "Rename", self.rename, [2, 1])
        action_button(form, "Remove", self.remove, [3, 1], color="#dc2626")

        self.refresh()

    def selected_product(self):
        if self.product_list.value is None:
            return None

        code = self.product_list.value.split()[0]
        return self.inventory.find(code)

    def show_selected(self):
        product = self.selected_product()

        if product is None:
            self.details_text.value = "Select a product"
            return

        fee = product.calculate_delivery_fee(1)
        self.details_text.value = (
            f"{product.name}\n"
            f"Code: {product.product_code}\n"
            f"Stock: {product.stock}\n"
            f"Delivery for one: PHP {fee:,.2f}"
        )

        if product.history:
            self.details_text.value += f"\nLast: {product.history[-1]}"

    def refresh(self):
        selected = self.product_list.value
        self.product_list.clear()

        for product in self.inventory.items:
            self.product_list.append(str(product))
            if selected and selected.split()[0] == product.product_code:
                self.product_list.value = str(product)

        self.show_selected()

    def restock(self):
        product = self.selected_product()

        if product is None:
            self.app.warn("Restock", "Select a product first")
            return

        try:
            quantity = read_quantity(self.quantity_box.value)
            product.restock(quantity)
        except ValueError as error:
            self.app.error("Restock failed", str(error))

        self.refresh()

    def sell(self):
        product = self.selected_product()

        if product is None:
            self.app.warn("Sell", "Select a product first")
            return

        try:
            quantity = read_quantity(self.quantity_box.value)
            product.sell(quantity)
        except ValueError as error:
            self.app.error("Sell failed", str(error))

        self.refresh()

    def rename(self):
        product = self.selected_product()

        if product is None:
            self.app.warn("Rename", "Select a product first")
            return

        try:
            product.rename(self.name_box.value)
        except ValueError as error:
            self.app.error("Rename failed", str(error))

        self.refresh()

    def remove(self):
        product = self.selected_product()

        if product is None:
            self.app.warn("Remove", "Select a product first")
            return

        try:
            self.inventory.remove(product.product_code)
        except ValueError as error:
            self.app.error("Remove failed", str(error))

        self.refresh()

    def run(self):
        self.app.display()
