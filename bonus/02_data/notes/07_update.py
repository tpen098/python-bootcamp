from sqlalchemy.orm import Session

from models import Employee, engine

with Session(engine) as session:
    ana = session.get(Employee, "E001")
    ana.leave_days = 12
    session.commit()

    print(session.get(Employee, "E001"))
