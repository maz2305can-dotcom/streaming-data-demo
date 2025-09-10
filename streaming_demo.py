import os
import json
import time
import random
import pandas as pd
from datetime import datetime


# -----------------------------
# CONFIG
# -----------------------------

BRONZE_PATH = "data/bronze/events.jsonl"
SILVER_PATH = "data/silver/events_clean.parquet"
GOLD_PATH = "data/gold/events_summary.csv"


os.makedirs("data/bronze", exist_ok=True)
os.makedirs("data/silver", exist_ok=True)
os.makedirs("data/gold", exist_ok=True)


# -----------------------------
# SIMULATED EVENT PRODUCER
# -----------------------------

def produce_events(n=10, delay=0.5):
"""Simulate producing n random user events."""

with open(BRONZE_PATH, "a") as f:
for _ in range(n):
event = {
"user_id": random.randint(1000, 1100),
"action": random.choice(["click", "view", "purchase"]),
"value": round(random.uniform(10.0, 500.0), 2),
"ts": datetime.utcnow().isoformat()
}
f.write(json.dumps(event) + "\n")
print(f"[PRODUCE] {event}")
time.sleep(delay)


# -----------------------------
# EVENT CONSUMER / TRANSFORMER
# -----------------------------

def consume_events():

"""Read raw events, clean, and store to Silver."""

events = []
with open(BRONZE_PATH, "r") as f:
for line in f:
try:
events.append(json.loads(line))
except json.JSONDecodeError:
continue
df = pd.DataFrame(events)
if not df.empty:
df["ts"] = pd.to_datetime(df["ts"])
df.to_parquet(SILVER_PATH, index=False)
print(f"[CONSUME] Clean events saved to {SILVER_PATH}")
return df


# -----------------------------
# AGGREGATION (GOLD)
# -----------------------------

def aggregate_events(df):
summary = df.groupby("action").agg(
total_events=("action", "count"),
total_value=("value", "sum"),
avg_value=("value", "mean")
).reset_index()
summary.to_csv(GOLD_PATH, index=False)
print(f"[AGGREGATE] Summary saved to {GOLD_PATH}")
return summary


# -----------------------------
# MAIN
# -----------------------------

if __name__ == "__main__":
print("--- STREAMING DATA DEMO ---")
produce_events(n=15, delay=0.1)
df = consume_events()
if not df.empty:
aggregate_events(df)
print("Pipeline completed!")
