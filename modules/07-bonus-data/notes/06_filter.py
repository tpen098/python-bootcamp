from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Employee, engine

query = (
    select(Employee)
    .where(Employee.leave_days > 0)
    .order_by(Employee.leave_days)
)

with Session(engine) as session:
    for employee in session.scalars(query):
        print(employee.name, employee.leave_days)
