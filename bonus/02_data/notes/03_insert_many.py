from sqlalchemy.orm import Session

from models import Employee, engine

staff = [
    Employee(employee_id="E002", name="Ben Santos", leave_days=10),
    Employee(employee_id="E003", name="Carla Diaz"),
]

with Session(engine) as session:
    session.add_all(staff)
    session.commit()
