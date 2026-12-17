from guizero import App, Box, ListBox, PushButton, Text, TextBox


def read_days(text):
    if not text.strip().isdecimal():
        raise ValueError("Days must be a whole number")

    return int(text)


def action_button(master, text, command, grid, color="#2563eb"):
    button = PushButton(master, text=text, command=command, grid=grid, width=9)
    button.bg = color
    button.text_color = "white"
    return button


class EmployeeApp:
    def __init__(self, company):
        self.company = company

        self.app = App(title="Employee Manager", width=640, height=360, bg="#f8fafc")
        Text(
            self.app, text="Employee Manager", size=18, bold=True,
            color="white", bg="#1e3a5f", width="fill", height=2,
        )
        Box(self.app, width="fill", height=12)

        body = Box(self.app, layout="grid")
        self.employee_list = ListBox(
            body, items=[], command=self.show_selected,
            width=220, height=230, grid=[0, 0],
        )
        self.employee_list.bg = "white"

        details = Box(body, grid=[1, 0], align="top")
        self.details_text = Text(details, text="Select an employee", size=13)
        Box(details, width="fill", height=8)

        form = Box(details, layout="grid")
        Text(form, text="Days", grid=[0, 0])
        self.days_box = TextBox(form, width=10, grid=[1, 0])
        action_button(form, "Add leave", self.add_leave, [2, 0])
        action_button(form, "Take leave", self.take_leave, [3, 0])

        Text(form, text="New name", grid=[0, 1])
        self.name_box = TextBox(form, width=10, grid=[1, 1])
        action_button(form, "Rename", self.rename, [2, 1])
        action_button(form, "Remove", self.remove, [3, 1], color="#dc2626")

        self.refresh()

    def selected_employee(self):
        if self.employee_list.value is None:
            return None

        code = self.employee_list.value.split()[0]
        return self.company.find(code)

    def show_selected(self):
        employee = self.selected_employee()

        if employee is None:
            self.details_text.value = "Select an employee"
            return

        pay = employee.calculate_pay(1)
        self.details_text.value = (
            f"{employee.name}\n"
            f"ID: {employee.employee_id}\n"
            f"Leave: {employee.leave_days} days\n"
            f"Pay for one day: PHP {pay:,.2f}"
        )

        if employee.history:
            self.details_text.value += f"\nLast: {employee.history[-1]}"

    def refresh(self):
        selected = self.employee_list.value
        self.employee_list.clear()

        for employee in self.company.items:
            self.employee_list.append(str(employee))
            if selected and selected.split()[0] == employee.employee_id:
                self.employee_list.value = str(employee)

        self.show_selected()

    def add_leave(self):
        employee = self.selected_employee()

        if employee is None:
            self.app.warn("Add leave", "Select an employee first")
            return

        try:
            days = read_days(self.days_box.value)
            employee.add_leave(days)
        except ValueError as error:
            self.app.error("Add leave failed", str(error))

        self.refresh()

    def take_leave(self):
        employee = self.selected_employee()

        if employee is None:
            self.app.warn("Take leave", "Select an employee first")
            return

        try:
            days = read_days(self.days_box.value)
            employee.take_leave(days)
        except ValueError as error:
            self.app.error("Take leave failed", str(error))

        self.refresh()

    def rename(self):
        employee = self.selected_employee()

        if employee is None:
            self.app.warn("Rename", "Select an employee first")
            return

        try:
            employee.rename(self.name_box.value)
        except ValueError as error:
            self.app.error("Rename failed", str(error))

        self.refresh()

    def remove(self):
        employee = self.selected_employee()

        if employee is None:
            self.app.warn("Remove", "Select an employee first")
            return

        try:
            self.company.remove(employee.employee_id)
        except ValueError as error:
            self.app.error("Remove failed", str(error))

        self.refresh()

    def run(self):
        self.app.display()
