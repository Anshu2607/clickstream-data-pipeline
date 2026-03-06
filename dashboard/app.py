import streamlit as st
import psycopg2
import pandas as pd

conn = psycopg2.connect(
    host="localhost",
    database="clickstream",
    user="postgres",
    password="skyler@26",
    port="5432"
)

query = "SELECT * FROM page_visits"
df = pd.read_sql(query, conn)

st.title("Clickstream Analytics Dashboard")

st.write("Page Visit Data")
st.dataframe(df)

st.bar_chart(df.set_index("page"))