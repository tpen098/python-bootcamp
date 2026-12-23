from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker


class Base(DeclarativeBase):
    pass


class Employee(Base):
    __tablename__ = "employees"

    employee_id: Mapped[str] = mapped_column(primary_key=True)
    name: Mapped[str]
    leave_days: Mapped[int] = mapped_column(default=0)

    def __str__(self):
        return f"{self.employee_id} {self.name} ({self.leave_days} days)"


class Company:
    def __init__(self, path):
        engine = create_engine(f"sqlite:///{path}")
        Base.metadata.create_all(engine)
        self.sessions = sessionmaker(engine, expire_on_commit=False)

    @property
    def items(self):
        with self.sessions() as session:
            return list(session.scalars(select(Employee)))

    def find(self, code):
        with self.sessions() as session:
            return session.get(Employee, code)

    def add(self, employee):
        if self.find(employee.employee_id) is not None:
            raise ValueError("Employee already exists")

        with self.sessions.begin() as session:
            session.add(employee)

    def save(self, employee):
        with self.sessions.begin() as session:
            session.merge(employee)

    def remove(self, code):
        with self.sessions.begin() as session:
            employee = session.get(Employee, code)
            if employee is None:
                raise ValueError("Employee not found")

            session.delete(employee)


company = Company("saved_company.db")

if company.find("E001") is None:
    ana = Employee(
        employee_id="E001", name="Ana Cruz", leave_days=15
    )
    company.add(ana)

ana = company.find("E001")
ana.leave_days -= 1
company.save(ana)

for employee in company.items:
    print(employee)
