import pandas as pd
import psycopg2

# Load processed dataset
df = pd.read_parquet("data_lake/processed/page_visits.parquet")

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    database="clickstream",
    user="postgres",
    password="skyler@26",
    port="5432"
)

cur = conn.cursor()

# Insert rows into table
for _, row in df.iterrows():
    cur.execute(
        "INSERT INTO page_visits (page, visits) VALUES (%s, %s)",
        (row["page"], int(row["visits"]))
    )

conn.commit()

cur.close()
conn.close()

print("Data successfully loaded into PostgreSQL")