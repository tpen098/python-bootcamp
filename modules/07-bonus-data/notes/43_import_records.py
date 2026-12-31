import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///tickets.db")
tickets = pd.read_csv("data/tickets.csv")

tickets.to_sql("tickets", engine, if_exists="replace", index=False)
print(len(pd.read_sql_table("tickets", engine)), "tickets saved")
