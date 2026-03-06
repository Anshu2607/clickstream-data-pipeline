from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

pages = ["/home", "/products", "/cart", "/profile", "/checkout"]
actions = ["view", "click", "purchase"]

while True:
    event = {
        "user_id": random.randint(1,1000),
        "page": random.choice(pages),
        "action": random.choice(actions),
        "timestamp": time.time()
    }

    producer.send("clickstream-events", event)
    print("Sent event:", event)

    time.sleep(1)