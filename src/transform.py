import pandas as pd

def transform_data(df: pd.DataFrame):  
    
    print("starting data transformation")

#convert order to order-time
    df["order_date"]=pd.to_datetime(df["order_date"],errors ="coerce")

    df=df.dropna(subset=["order_date"])

    df=df[df["order_date"].dt.year <=2025]

    df["Total_Amount"] =df["price"] * df["quantity"]

    print("Transformation complete")

    print(f"final rows: {len(df)}")

    return df


if __name__ == "__main__":
    from extract import extract_path

    raw_df=extract_path()
    clean_df = transform_data(raw_df)

    print("\n transformation data preview:")
    print(clean_df)




