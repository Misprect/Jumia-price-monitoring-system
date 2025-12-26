import pandas as pd

def daily_summary(df_clean: pd.DataFrame) -> dict:
    return {
        "total_products": int(df_clean.shape[0]),
        "avg_price": float(df_clean["price"].mean()),
        "min_price": float(df_clean["price"].min()),
        "max_price": float(df_clean["price"].max()),
        "median_price": float(df_clean["price"].median())  
    }

def top_expensive(df_clean: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    return df_clean.sort_values("price", ascending= False).head(n)[
        ["product_name", "price", "product_url"]
    ]


def price_bins(df_clean: pd.DataFrame) -> pd.DataFrame:
    bins = [0, 1000, 5000, 10000, 20000, 50000, 100000, float("inf")]
    labels = ["0-1k", "1k-5k", "5k-10k", "10k-20k", "20k-50k", "50k-100k", "100k+"]
    s = pd.cut(df_clean["price"], bins=bins, labels=labels, include_lowest=True)
    out = s.value_counts().sort_index().reset_index()
    out.columns = ["price_range", "count"]
    return out

def category_summary(df_clean):
    return (
        df_clean
        .groupby("category")
        .agg(
            total_products=("product_id", "count"),
            avg_price=("price", "mean"),
            min_price=("price", "min"),
            max_price=("price", "max")
        )
        .reset_index()
    )
