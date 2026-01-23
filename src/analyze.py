import pandas as pd
from sqlalchemy import create_engine
import yaml
from urllib.parse import quote_plus

def run_analysis():
    print("\n📊 STARTING DATA ANALYSIS\n")

    # Load config
    with open("config/config.yaml", "r") as f:
        config = yaml.safe_load(f)

    db = config["database"]
    password = quote_plus(db["password"])

    # Create DB connection
    engine = create_engine(
        f"postgresql+psycopg2://{db['user']}:{password}@{db['host']}:{db['port']}/{db['name']}"
    )

    print("🔗 DB Connection URL:")
    print(engine.url, "\n")

    # --- TOTAL REVENUE ---
    q_total = 'SELECT SUM("Total_Amount") AS total_revenue FROM raw_data;'
    total_revenue = pd.read_sql(q_total, engine)

    print("💰 Total Revenue:")
    print(total_revenue, "\n")

    # --- PRODUCT-WISE REVENUE (CASE-INSENSITIVE) ---
    q_product = """
        SELECT LOWER(product) AS product, SUM("Total_Amount") AS revenue
        FROM raw_data
        GROUP BY LOWER(product)
        ORDER BY revenue DESC;
    """
    product_revenue = pd.read_sql(q_product, engine)
    print("📦 Product-wise Revenue:")
    print(product_revenue, "\n")

    # --- YEAR-WISE REVENUE TREND ---
    q_year = '''
        SELECT EXTRACT(YEAR FROM order_date) AS year, SUM("Total_Amount") AS revenue
        FROM raw_data
        GROUP BY year
        ORDER BY year;
    '''
    year_revenue = pd.read_sql(q_year, engine)
    print("📈 Year-wise Revenue Trend:")
    print(year_revenue, "\n")


if __name__ == "__main__":
    run_analysis()
