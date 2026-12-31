from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


class Base(DeclarativeBase):
    pass


class Product(Base):
    __tablename__ = "products"

    product_code: Mapped[str] = mapped_column(primary_key=True)
    name: Mapped[str]
    stock: Mapped[int]


engine = create_engine("sqlite://")  # in memory, no file
Base.metadata.create_all(engine)

with Session(engine) as session:
    session.add_all([
        Product(product_code="P001", name="Mouse", stock=20),
        Product(product_code="P002", name="Keyboard", stock=10),
        Product(product_code="P003", name="Cable", stock=4),
    ])
    session.commit()

    # TODO: Select the products with less than 15 in stock, lowest first
    # TODO: Print the name and stock of each one
