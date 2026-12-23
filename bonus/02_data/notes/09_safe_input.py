from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Employee, engine

typed = "x' OR 'a' = 'a"
query = select(Employee).where(Employee.employee_id == typed)
print(query)

with Session(engine) as session:
    print(session.scalars(query).all())
