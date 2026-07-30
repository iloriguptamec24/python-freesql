import os
import oracledb
import pandas as pd
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.title("📊 ITSM Performance Metrics Dashboard")

# Function to run stored procedure
def run_itsm_procedure():
    try:
        conn = oracledb.connect(
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASS"),
            dsn=os.getenv("DB_DSN")
        )
        cursor = conn.cursor()
        cursor.callproc("generate_itsm_perf_metrics")
        conn.commit()
        cursor.close()
        conn.close()
        return True, "Metrics generated successfully!"
    except Exception as e:
        return False, str(e)

# Trigger Button
if st.button("🔄 Generate ITSM Metrics", type="primary"):
    with st.spinner("Running procedure on Oracle DB..."):
        success, msg = run_itsm_procedure()
        if success:
            st.success(msg)
        else:
            st.error(f"Error: {msg}")

# Fetch and display the resulting table after running the procedure
query = "SELECT * FROM itsm_perf_metrics_result"
if st.button("📋 Load Metrics Data"):
    conn = oracledb.connect(
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASS"),
        dsn=os.getenv("DB_DSN")
    )
    df = pd.read_sql(query, conn)
    conn.close()
    st.dataframe(df, use_container_width=True)