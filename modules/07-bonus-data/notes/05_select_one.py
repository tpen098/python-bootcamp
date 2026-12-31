from sqlalchemy.orm import Session

from models import Employee, engine

with Session(engine) as session:
    print(session.get(Employee, "E001"))
    print(session.get(Employee, "E999"))
