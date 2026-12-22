from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Employee, engine

with Session(engine) as session:
    carla = session.get(Employee, "E003")
    session.delete(carla)
    session.commit()

    for employee in session.scalars(select(Employee)):
        print(employee)
