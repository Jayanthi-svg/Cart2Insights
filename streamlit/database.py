import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "mysql+pymysql://root:1234@localhost/cartinsights_db"
)

def run_query(query):
    return pd.read_sql(query, engine)