from datetime import datetime, timedelta
import pandas as pd

from src.scrape_jumia import scrape_jumia_all_products
from src.validate_clean import validate_and_clean
from src.storage import ensure_folders, save_raw, save_clean, append_history

from src.analytics import (
    daily_summary,
    top_expensive,
    price_bins,
    category_summary
)

from src.dashboard import (
    save_price_distribution,
    save_top10_bar,
    save_category_trend
)

from src.monitor_prices import detect_price_changes
from src.time_series_analysis import category_price_trend
from src.deals import detect_deals


def run(pages: int = 5):
    ensure_folders()

    # Data Acquisition
    df_raw = scrape_jumia_all_products(pages=pages)
    today = datetime.now().strftime("%Y-%m-%d")

    raw_path = save_raw(df_raw, today)
    print(f"[OK] Raw data saved → {raw_path}")

    # Data Validation & Cleaning
    df_clean = validate_and_clean(df_raw)
    clean_path = save_clean(df_clean, today)
    print(f"[OK] Clean data saved → {clean_path}")

    # Historical Storage
    hist_path = append_history(df_clean)
    history = pd.read_csv(hist_path)
    print(f"[OK] History updated → {hist_path}")

    # Core Analytics
    summary = daily_summary(df_clean)
    print("\n📊 DAILY SUMMARY")
    for k, v in summary.items():
        print(f"- {k}: {v}")

    df_top = top_expensive(df_clean, n=10)
    df_bins = price_bins(df_clean)
    df_category = category_summary(df_clean)

    df_top.to_csv("reports/top10_today.csv", index=False)
    df_bins.to_csv("reports/price_bins_today.csv", index=False)
    df_category.to_csv("reports/category_summary_today.csv", index=False)

    print("[OK] Analytics reports generated")

    # Visual Dashboard
    save_price_distribution(df_clean, "reports/figures/price_distribution.png")
    save_top10_bar(df_top, "reports/figures/top10_expensive.png")
    print("[OK] Dashboard figures saved")

    # Time-Series Analysis
    trend_df = category_price_trend(history)
    trend_df.to_csv("reports/category_price_trend.csv", index=False)
    save_category_trend(trend_df, "reports/figures/category_trend.png")
    print("[OK] Category price trend generated")

    # Price Change Detection
    yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

    if (history["scrape_date"] == yesterday).any():
        changed = detect_price_changes(history, today=today, yesterday=yesterday)
        changed.to_csv("reports/price_changes_vs_yesterday.csv", index=False)
        print(f"[OK] Price changes detected → {len(changed)} products")
    else:
        print("[INFO] No yesterday data yet (run tomorrow)")

    # Deal Recommendation Engine
    deals = detect_deals(history, today)

    if not deals.empty:
        deals.to_csv("reports/deal_recommendations.csv", index=False)
        print(f"[OK] Deals identified → {len(deals)} products")
    else:
        print("[INFO] No strong deals today")


if __name__ == "__main__":
    run(pages=5)
