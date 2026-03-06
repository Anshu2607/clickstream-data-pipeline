from kafka import KafkaConsumer
import json
import pandas as pd
import psycopg2

# -----------------------------
# Connect to PostgreSQL
# -----------------------------
conn = psycopg2.connect(
    host="localhost",
    database="clickstream",
    user="postgres",
    password="skyler@26",   # change if your password is different
    port="5432"
)

cur = conn.cursor()

# -----------------------------
# Kafka Consumer
# -----------------------------
consumer = KafkaConsumer(
    'clickstream-events',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

events = []

print("\nListening for Kafka events...\n")

# -----------------------------
# Streaming Loop
# -----------------------------
for message in consumer:

    event = message.value
    print("Received event:", event)

    events.append(event)

    # process every 10 events
    if len(events) >= 10:

        df = pd.DataFrame(events)

        page_visits = df.groupby("page").size().reset_index(name="visits")

        print("\nAggregated Page Visits:\n")
        print(page_visits)

        # insert into PostgreSQL
        for _, row in page_visits.iterrows():
            cur.execute(
                "INSERT INTO page_visits (page, visits) VALUES (%s, %s)",
                (row["page"], int(row["visits"]))
            )

        conn.commit()

        print("\nData inserted into PostgreSQL\n")

        events.clear()