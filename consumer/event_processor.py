import pandas as pd

# read raw events
df = pd.read_json("data_lake/raw/events.json", lines=True)

# aggregate page visits
page_visits = df.groupby("page").size().reset_index(name="visits")

print("\nPage Visit Summary:\n")
print(page_visits)

# save processed dataset
page_visits.to_parquet("data_lake/processed/page_visits.parquet")

print("\nProcessed data saved to data_lake/processed/")