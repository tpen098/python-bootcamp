from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Employee, engine

with Session(engine) as session:
    for employee in session.scalars(select(Employee)):
        print(employee)
