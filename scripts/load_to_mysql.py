import pandas as pd
from sqlalchemy import create_engine
# Read cleaned CSV
customers_df = pd.read_csv("data/cleaned_customers.csv")
print(customers_df.head())
# Create MySQL connection
engine = create_engine(
    "mysql+pymysql://root:admin@localhost:3306/food_delivery_db"
)
# Load data into MySQL
customers_df.to_sql(
    name="customers",
    con=engine,
    if_exists="append",
    index=False
)

print("Data loaded successfully into MySQL!")