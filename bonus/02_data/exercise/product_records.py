from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


class Base(DeclarativeBase):
    pass


# TODO: Define Product with product_code, name and stock


engine = create_engine("sqlite://")  # in memory, no file
Base.metadata.create_all(engine)

with Session(engine) as session:
    # TODO: Add Mouse (P001, 25) and Keyboard (P002, 10)
    # TODO: Sell 5 of P001, then print every product
    pass
