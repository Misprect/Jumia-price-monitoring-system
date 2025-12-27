import pandas as pd

def detect_price_changes(history_df: pd.DataFrame, today: str, yesterday: str) -> pd.DataFrame:
    df_today = history_df[history_df["scrape_date"] == today].copy()
    df_yday = history_df[history_df["scrape_date"] == yesterday].copy()

    merged = df_today.merge(
        df_yday[["product_id", "price"]].rename(columns={"price": "price_yesterday"}),
        on= "product_id",
        how= "left",
    )

    merged["price_change"] = merged["price"] - merged["price_yesterday"]
    merged["change_type"] = merged["price_yesterday"].apply(lambda x: "new" if pd.isna(x) else "existing")

    #Only keep rows with known yesterday price and changed today
    changed = merged[(merged["change_type"] == "existing") & (merged["price_change"] != 0)].copy()
    changed = changed.sort_values("price_changes", ascending= True)

    return changed