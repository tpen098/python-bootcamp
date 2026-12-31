from sqlalchemy.orm import Session

from models import Employee, engine

with Session(engine) as session:
    ana = Employee(employee_id="E001", name="Ana Cruz", leave_days=15)
    session.add(ana)
    session.commit()
