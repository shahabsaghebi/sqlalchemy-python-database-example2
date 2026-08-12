from sqlalchemy import create_engine
import pandas as pd

# Create database connection
engine = create_engine("your_database_connection")

# SQL query
query = """
SELECT *
FROM sales
WHERE amount > 1000
"""

# Load query results into Pandas
df = pd.read_sql(query, engine)

print(df.head())
