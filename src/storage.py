from pathlib import Path    
import pandas as pd

def ensure_folders():
    Path("data/raw").mkdir(parents= True, exist_ok= True)
    Path("data/clean").mkdir(parents= True, exist_ok= True)
    Path("data/history").mkdir(parents= True, exist_ok= True)
    Path("reports/figures").mkdir(parents= True, exist_ok= True)

def save_raw(df, scrape_date: str) -> str:
    path = f"data/raw/jumia_raw_{scrape_date}.csv"
    df.to_csv(path, index= False, encoding= "utf-8")
    return path

def save_clean(df, scrape_date: str) -> str:
    path = f"data/clean/jumia_clean_{scrape_date}.csv"
    df.to_csv(path, index= False, encoding= "utf-8")
    return path

def append_history(df_clean: pd.DataFrame) -> str:
    hist_path = Path("data/history/jumia_history.csv")
    if hist_path.exists():
        old = pd.read_csv(hist_path)
        combined = pd.concat([old, df_clean], ignore_index= True)
        combined = combined.drop_duplicates(subset=["scrape_date", "product_id"])
    else:
        combined = df_clean.copy()
    combined.to_csv(hist_path, index= False, encoding= "utf-8")
    return str(hist_path)
    