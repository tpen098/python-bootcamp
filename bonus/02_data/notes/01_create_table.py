from sqlalchemy.schema import CreateTable

from models import Base, Employee, engine

Base.metadata.create_all(engine)

table = CreateTable(Employee.__table__)
print(table.compile(engine))
