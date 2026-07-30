import os
import oracledb
import pandas as pd
import streamlit as st
from dotenv import load_dotenv

# Load credentials from .env
load_dotenv()

# --- Page Configuration ---
st.set_page_config(
    page_title="Oracle Database Explorer",
    page_icon="🔍",
    layout="wide"
)

st.title("⚡ Oracle DB Explorer")
st.caption("Connected to Freesql Oracle Instance")

# --- Database Fetching Logic (Cached for Performance) ---
@st.cache_data(ttl=300)
def fetch_data(query):
    try:
        connection = oracledb.connect(
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASS"),
            dsn=os.getenv("DB_DSN")
        )
        # Fetch directly into a Pandas DataFrame
        df = pd.read_sql(query, connection)
        connection.close()
        return df, None
    except Exception as e:
        return None, str(e)

# --- UI Controls ---
with st.sidebar:
    st.header("Query Settings")
    
    # Custom Query Input or Presets
    query = st.text_area(
        "SQL Query:", 
        value="SELECT * FROM DUAL", 
        height=100
    )
    
    run_btn = st.button("Run Query", type="primary")

# --- UI Display ---
if run_btn or query:
    with st.spinner("Executing query..."):
        df, error = fetch_data(query)

    if error:
        st.error(f"❌ Database Error: {error}")
    elif df is not None:
        # Display Metrics
        col1, col2 = st.columns(2)
        col1.metric("Rows Returned", len(df))
        col2.metric("Total Columns", len(df.columns))

        st.subheader("Data Results")
        
        # Interactive Table (Sortable, Searchable, Scalable)
        st.dataframe(
            df, 
            use_container_width=True,
            hide_index=True
        )

        # Download Option
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download CSV",
            data=csv,
            file_name="query_results.csv",
            mime="text/csv"
        )