# 📈 Financial Pulse Analyzer

A production-grade financial data pipeline that ingests live stock data, calculates risk metrics (Volatility & Sharpe Ratio), and generates interactive dashboards. Fully containerized with Docker.

---

## 🏗️ Architecture
This project follows a modular **ETL (Extract, Transform, Load)** pipeline structure:

1.  **Ingestion:** Fetches 2 years of daily data for `AAPL`, `TSLA`, `NVDA` via Yahoo Finance.
2.  **Processing:** Cleans metadata, handles missing values, and calculates **Daily Returns**.
3.  **Analysis:** Computes **Annualized Volatility** and **Sharpe Ratios** to rank stock performance.
4.  **Visualization:** Generates interactive HTML Line Charts and Risk Histograms using **Plotly**.

## 🚀 Tech Stack
* **Language:** Python 3.11
* **Libraries:** Pandas, NumPy, yfinance, Plotly
* **DevOps:** Docker, Docker Compose
* **Version Control:** Git

---

## 🛠️ How to Run

### Option 1: The "Pro" Way (Docker) 🐳
Ensure Docker Desktop is running, then execute:

```bash
docker-compose up --build 
```

* **Result:** The pipeline runs automatically.
* **Output:** Check data/charts/ for the HTML dashboards and data/metrics.csv for the risk report.

### Option 2: The Manual Way (Local Python) 🐍
1. Create Environment:

```Bash
python -m venv venv
source venv/Scripts/activate  # (Git Bash)
# OR: .\venv\Scripts\activate # (PowerShell)
```

2. Install Dependencies:

```Bash
pip install -r requirements.txt
```

3. Run Pipeline:

```Bash
python src/scripts/ingest_data.py
python src/scripts/processing.py
python src/scripts/analysis.py
python src/scripts/visualize.py
```
---
## 📂 Project Structure

```Plaintext
financial_pulse_analyzer/
├── data/
│   ├── raw/             # Raw CSVs from Yahoo Finance
│   ├── processed/       # Cleaned data with Returns
│   ├── charts/          # Interactive HTML Dashboards
│   └── metrics.csv      # Final Sharpe Ratio Report
├── src/
│   └── scripts/         # Production Code (Ingest -> Process -> Analyze -> Viz)
├── Dockerfile           # Docker Image instructions
├── docker-compose.yml   # Container orchestration
├── requirements.txt     # Python Dependencies
└── README.md            # You are reading this!
```
---

## 📊 Sample Output (Metrics)

Example generated on Feb 2026:
```
Ticker   Annual Return   Volatility   Sharpe Ratio
NVDA        150.2%         45.3%          3.31
AAPL         20.5%         18.2%          1.12
```
---
*Created by Abhishek Dutta*
---
