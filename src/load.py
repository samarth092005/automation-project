from sqlalchemy import create_engine
from transform import transform_data
from extract import extract_path
import  yaml
from urllib.parse import quote_plus


def load_data():
    print("start loading")

    with open("config/config.yaml","r") as f:
        config = yaml .safe_load(f)

    db=config["database"]

    password = quote_plus(db["password"])

    engine = create_engine(
        f"postgresql+psycopg2://{db['user']}:{password}@{db['host']}:{db['port']}/{db['name']}"
    )

    raw_df = extract_path()
    clean_df = transform_data(raw_df)

    clean_df.to_sql(name=db["table"],con=engine,if_exists="append",index=False)
    print("data succesfully loaded into postgresql")

if __name__=="__main__":
        load_data()