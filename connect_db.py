import os
import oracledb
from dotenv import load_dotenv

# 1. Load variables from .env into environment
load_dotenv()

# 2. Fetch configuration securely from environment variables
db_user = os.getenv("DB_USER")
db_pass = os.getenv("DB_PASS")
db_dsn = os.getenv("DB_DSN")

try:
    # 3. Connect using environment variables
    connection = oracledb.connect(
        user=db_user,
        password=db_pass,
        dsn=db_dsn
    )

    print("Successfully connected to Oracle Database!")

    cursor = connection.cursor()
    for result in cursor.execute("SELECT * FROM CMDB_CI"):
        print("Result:", result)

    cursor.close()
    connection.close()

except Exception as e:
    print(f"Connection failed: {e}")