import pandas as pd
import yaml 

def extract_path():
    with open("config/config.yaml","r") as file:
        config=yaml.safe_load(file)

    csv_path = config["source"]["path"]

    df=pd.read_csv(csv_path)

    print("entracted sucessfully")
    print(df)

    return df

if __name__=="__main__":
    extract_path()
    