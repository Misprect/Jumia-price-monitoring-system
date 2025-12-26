import pandas as pd


def product_price_trend(history_df: pd.DataFrame, product_id: str):
    df = history_df[history_df["product_id"] == product_id].copy()
    df = df.sort_values("scrape_date")

    df["price_change"] = df["price"].diff()
    return df[["scrape_date", "price", "price_change"]]


def category_price_trend(history_df: pd.DataFrame):
    df = history_df.copy()
    df["scrape_date"] = pd.to_datetime(df["scrape_date"])

    trend = (
        df.groupby(["scrape_date", "category"])
        .agg(avg_price=("price", "mean"))
        .reset_index()
    )

    return trend
