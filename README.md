# Inventory Monitoring System – UMKM Shuttlecock Manufacturer

A web-based inventory monitoring app built with **Python, Streamlit, and SQLite** for a small shuttlecock manufacturer (UMKM Arjozz, Indonesia). Built as an Industrial Engineering capstone design project at Universitas Brawijaya.

## The problem
Stock of raw materials (e.g. goose feathers) and finished shuttlecocks was tracked manually. Checking how much stock was left took **10–15 minutes** per request, and orders were sometimes cancelled because stock levels were unclear.

## The solution
A single dashboard where staff record every stock movement and see current stock instantly.

- **Dashboard** – KPI cards and bar charts of current raw-material and finished-goods stock (Plotly)
- **Master data** – add, edit, and delete raw materials and finished goods (with grade and unit)
- **Stock movements** – record raw material in/out and finished goods in/out by date
- **Live stock calculation** – current stock = total in − total out, computed with SQL joins

Result: information search time dropped from **10–15 minutes to 5–10 seconds**.

## Design method
- Needs analysis with the **PIECES** framework (Performance, Information, Economics, Control, Efficiency, Service)
- Solution design with **Morris Asimow's design morphology**
- Relational database design: master tables + transaction tables (in/out) linked by foreign keys

## Tech stack
Python · Streamlit (multipage navigation) · SQLite · pandas · Plotly

## Run locally
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```
The SQLite database (`inventory.db`) is created automatically on first run.

## Project structure
```
streamlit_app.py      # navigation
db_setup.py           # database schema
pages/                # dashboard, master data, stock in/out pages
```

## Roadmap
- Stock reports per period (raw materials and finished goods)
- Reorder recommendations (EOQ, reorder point, safety stock)

## Team & my role
Group capstone project (Kelompok 5). **My role:** [fill in, e.g. requirements analysis with the UMKM owner, database design, built the Streamlit pages].
