# Streaming Data Demo

This repository contains a simple *streaming pipeline* built in Python to demonstrate a medallion-style architecture (Bronze → Silver → Gold) for event-driven data engineering workflows.

The pipeline simulates a producer generating random user events and a consumer that processes these events into curated datasets.

---

## 📂 Project Structure
```
├── data/
│   ├── bronze/   # Raw events (JSON Lines)
│   ├── silver/   # Cleaned events (Parquet)
│   └── gold/     # Aggregated summary (CSV)
├── streaming_pipeline.py   # Main streaming simulation script
├── requirements.txt        # Python dependencies
└── README.md               # Documentation
```

---

## ⚙️ Requirements
- Python 3.8+
- Install dependencies:
```bash
pip install -r requirements.txt
```

*requirements.txt*
```
pandas
pyarrow   # needed for parquet support
```

---

## 🚀 Running the Pipeline

1. Run the pipeline:
```bash
python streaming_pipeline.py
```

2. Outputs will be written to the `data/` folder:
   - Bronze → `events.jsonl`
   - Silver → `events_clean.parquet`
   - Gold → `events_summary.csv`

---

# 🧱 Medallion Architecture
- Bronze Layer → Raw events captured as JSON Lines.
- Silver Layer → Cleaned and normalized events (flattened, typed, Parquet format).
- Gold Layer → Aggregated business-ready dataset (event counts, totals, averages).

---

# 📊 Example Output (Gold Layer)
```csv
action,total_events,total_value,avg_value
click,7,1200.50,171.50
view,5,300.00,60.00
purchase,3,750.00,250.00
```

---

# ✨ Highlights
- Demonstrates *real-time style ingestion* with producers and consumers.
- Applies *medallion data modeling principles*.
- Provides a foundation to extend into *Kafka, Event Hub, or Pub/Sub* streaming frameworks.

---

👤 Author: Marcus Eberhardt  
📧 maz2305@me.com  
🔗 [LinkedIn](https://linkedin.com/in/marcus-eberhardt-1401886)
