import os
import oracledb
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

# 1. Connect
conn = oracledb.connect(
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASS"),
    dsn=os.getenv("DB_DSN")
)

try:
    cursor = conn.cursor()

    # 2. Call Stored Procedure
    print("Generating metrics...")
    cursor.callproc("GUPTACK9818379971_SCHEMA_72JG9.generate_itsm_perf_metrics")
    conn.commit()

    # 3. Fetch data without triggering Pandas UserWarning
    print("Fetching results...")
    
    # Query without explicit schema prefix
    query = "SELECT * FROM ITSM_PERF_METRICS_RESULT"
    cursor.execute(query)

    columns = [col[0] for col in cursor.description]
    data = cursor.fetchall()

    df = pd.DataFrame(data, columns=columns)
    
    print("\n--- Metrics Summary ---")
    print(df)

    cursor.close()

except oracledb.DatabaseError as e:
    print(f"\n❌ Oracle Error: {e}")

finally:
    conn.close()