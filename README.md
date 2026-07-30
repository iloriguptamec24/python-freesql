# 📊 ITSM Oracle Performance Metrics Pipeline & Dashboard

An end-to-end Python and Oracle Database solution designed to compute, persist, and display ITSM performance metrics (such as MTTR and SLA breach rates) using **`python-oracledb`**, **PL/SQL Stored Procedures**, and a **Streamlit Web UI**.

---

## 🛠️ Key Features

* **Oracle Cloud Connection:** Lightweight Thin-mode connection to Oracle Database via TCPS TLS (no heavy C client dependencies required).
* **PL/SQL Engine:** Automated stored procedure `generate_itsm_perf_metrics` calculates ticket volumes, average MTTR (in hours), SLA breach counts, and overall compliance rates.
* **Automated Data Persistence:** Procedures write metric run records directly to the `ITSM_PERF_METRICS` table.
* **Interactive Web Dashboard:** Includes a Streamlit UI to run procedures on demand, inspect query results, view operational metrics, and export data directly to CSV.
* **Credential Protection:** Fully isolated environment configuration using `python-dotenv` and `.gitignore`.

---

## 📁 Repository Structure

```text
├── .env                  # Local environment secrets (Git-ignored)
├── .gitignore            # Excludes secrets & virtual environments
├── MTTR.py               # Main CLI script executing procedures & fetching metrics
├── app.py                # Streamlit Web Application Dashboard
├── requirements.txt      # Required Python packages
└── README.md             # Project documentation