import matplotlib.pyplot as plt
import pandas as pd


def save_price_distribution(df_clean: pd.DataFrame, out_path: str):
    plt.figure()
    df_clean["price"].hist(bins=30)
    plt.title("Jumia Price Distribution")
    plt.xlabel("Price (KSh)")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()


def save_top10_bar(df_top: pd.DataFrame, out_path: str):
    plt.figure()
    plt.barh(df_top["product_name"][::-1], df_top["price"][::-1])
    plt.title("Top 10 Most Expensive Products")
    plt.xlabel("Price (KSh)")
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()

def save_category_trend(trend_df, out_path):
    import matplotlib.pyplot as plt

    plt.figure(figsize=(10, 6))
    for cat in trend_df["category"].unique():
        temp = trend_df[trend_df["category"] == cat]
        plt.plot(temp["scrape_date"], temp["avg_price"], label=cat)

    plt.title("Category-wise Price Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Average Price")
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()