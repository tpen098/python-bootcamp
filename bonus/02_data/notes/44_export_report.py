import pandas as pd
from sqlalchemy import MetaData, Table, create_engine, select

engine = create_engine("sqlite:///tickets.db")
tickets = Table("tickets", MetaData(), autoload_with=engine)

query = select(tickets.c.Ticket, tickets.c.Hours).where(
    tickets.c.Priority == "High"
)
urgent = pd.read_sql(query, engine)

urgent.to_excel("urgent_tickets.xlsx", index=False)
print(urgent)
