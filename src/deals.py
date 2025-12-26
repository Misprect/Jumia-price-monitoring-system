import pandas as pd


def detect_deals(history_df, today, drop_threshold=0.20):
    today_df = history_df[history_df["scrape_date"] == today]

    avg_prices = (
        history_df
        .groupby("product_id")["price"]
        .mean()
        .reset_index()
        .rename(columns={"price": "historical_avg_price"})
    )

    merged = today_df.merge(avg_prices, on="product_id")

    merged["drop_percent"] = (
        (merged["historical_avg_price"] - merged["price"])
        / merged["historical_avg_price"]
    )

    deals = merged[merged["drop_percent"] >= drop_threshold]

    deals = deals.sort_values("drop_percent", ascending=False)

    return deals[
        [
            "product_name",
            "category",
            "price",
            "historical_avg_price",
            "drop_percent",
            "product_url"
        ]
    ]
