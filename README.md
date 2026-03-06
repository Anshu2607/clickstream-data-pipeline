# Real-Time Clickstream Data Pipeline

This project implements a real-time data engineering pipeline for processing website clickstream events.

## Architecture

Users → Kafka Producer → Kafka Topic → Streaming Consumer → PostgreSQL → Streamlit Dashboard

## Tech Stack

- Python
- Apache Kafka
- PostgreSQL
- Docker
- Streamlit
- Pandas

## Pipeline Flow

1. Fake user events are generated.
2. Events are sent to Kafka.
3. Kafka streams events to a consumer.
4. Consumer aggregates page visits.
5. Results are stored in PostgreSQL.
6. Streamlit dashboard visualizes analytics.

## Run the Project

Start infrastructure:
