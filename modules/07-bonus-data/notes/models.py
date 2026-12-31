from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Employee(Base):
    __tablename__ = "employees"

    employee_id: Mapped[str] = mapped_column(primary_key=True)
    name: Mapped[str]
    leave_days: Mapped[int] = mapped_column(default=0)

    def __str__(self):
        return f"{self.employee_id} {self.name} ({self.leave_days} days)"


engine = create_engine("sqlite:///company.db")
