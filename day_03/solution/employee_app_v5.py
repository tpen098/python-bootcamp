from abc import ABC, abstractmethod

from guizero import App, Box, ListBox, PushButton, Text, TextBox


class InsufficientLeaveError(ValueError):
    pass


class Employee(ABC):
    def __init__(self, employee_id, name, leave_days=0):
        if not employee_id.isalnum():
            raise ValueError("Employee ID must use only letters and digits")
        if leave_days < 0:
            raise ValueError("Leave days cannot be negative")

        self.employee_id = employee_id
        self.name = ""
        self.rename(name)
        self._leave_days = leave_days

    @property
    def leave_days(self):
        return self._leave_days

    def rename(self, new_name):
        if not new_name.strip():
            raise ValueError("Name cannot be empty")

        self.name = new_name.strip()

    def add_leave(self, days):
        if days <= 0:
            raise ValueError("Days must be positive")

        self._leave_days += days

    def take_leave(self, days):
        if days <= 0:
            raise ValueError("Days must be positive")

        if days > self._leave_days:
            raise InsufficientLeaveError(f"Only {self._leave_days} leave days left")

        self._leave_days -= days

    @abstractmethod
    def calculate_pay(self, days):
        pass

    def __str__(self):
        return f"{self.employee_id} {self.name} ({self._leave_days} days)"


class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name, leave_days=0, daily_rate=1200.0):
        super().__init__(employee_id, name, leave_days)
        self.daily_rate = daily_rate

    def calculate_pay(self, days):
        return self.daily_rate * days


class PartTimeEmployee(Employee):
    def calculate_pay(self, days):
        return 600 * days


class Company:
    def __init__(self):
        self.items = []

    def add(self, employee):
        if self.find(employee.employee_id) is not None:
            raise ValueError("Employee already exists")

        self.items.append(employee)

    def find(self, code):
        for employee in self.items:
            if employee.employee_id == code:
                return employee

        return None

    def remove(self, code):
        employee = self.find(code)

        if employee is None:
            raise ValueError("Employee not found")

        if employee.leave_days > 0:
            raise ValueError("Use or pay out the remaining leave first")

        self.items.remove(employee)


def create_sample_company():
    company = Company()
    company.add(FullTimeEmployee("E001", "Ana Cruz", 15, daily_rate=1500.0))
    company.add(FullTimeEmployee("E002", "Ben Santos", 10))
    company.add(PartTimeEmployee("E003", "Carla Diaz", 0))
    return company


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


def main():
    application = EmployeeApp(create_sample_company())
    application.run()


if __name__ == "__main__":
    main()
