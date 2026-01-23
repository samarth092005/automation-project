# src/status_full.py
import yaml
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError
from urllib.parse import quote_plus

from extract import extract_path
from transform import transform_data

def check_status():
    print("\n🔍 PROJECT STATUS CHECK\n")

    # 1️⃣ Config
    try:
        with open("config/config.yaml", "r") as f:
            config = yaml.safe_load(f)
        print("✅ Config loaded")
    except Exception as e:
        print("❌ Config load failed:", e)
        return

    # 2️⃣ Extract
    try:
        raw_df = extract_path()
        print(f"✅ Extract working | Rows: {len(raw_df)} Columns: {len(raw_df.columns)}")
    except Exception as e:
        print("❌ Extract failed:", e)
        raw_df = None

    # 3️⃣ Transform
    try:
        if raw_df is not None:
            clean_df = transform_data(raw_df)
            print(f"✅ Transform working | Final rows: {len(clean_df)}")
        else:
            clean_df = None
    except Exception as e:
        print("❌ Transform failed:", e)
        clean_df = None

    # 4️⃣ Load / DB
    load_status = False
    analysis_status = False
    try:
        db = config["database"]
        password = quote_plus(db["password"])
        engine = create_engine(
            f"postgresql+psycopg2://{db['user']}:{password}@{db['host']}:{db['port']}/{db['name']}"
        )
        with engine.connect() as conn:
            print("✅ PostgreSQL connection SUCCESS")

            # Check if table exists
            if engine.dialect.has_table(conn, "raw_data"):
                count = pd.read_sql("SELECT COUNT(*) FROM raw_data;", conn).iloc[0,0]
                print(f"✅ Load check: {count} rows in 'raw_data'")
                load_status = count > 0

                # Check if analysis works
                try:
                    total_rev = pd.read_sql('SELECT SUM("Total_Amount") AS total_revenue FROM raw_data;', conn)
                    print(f"✅ Analysis check: Total Revenue = {total_rev['total_revenue'].iloc[0]}")
                    analysis_status = True
                except Exception as e:
                    print("❌ Analysis query failed:", e)
            else:
                print("❌ Table 'raw_data' does not exist")
    except OperationalError as e:
        print("❌ PostgreSQL connection FAILED:", e)

    # Summary
    print("\n🎉 PROJECT STATUS SUMMARY:")
    print(f"- Extract: {'✅' if raw_df is not None else '❌'}")
    print(f"- Transform: {'✅' if clean_df is not None else '❌'}")
    print(f"- Load: {'✅' if load_status else '❌'}")
    print(f"- Analyze: {'✅' if analysis_status else '❌'}")

if __name__ == "__main__":
    check_status()
