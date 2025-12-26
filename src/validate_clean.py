import pandas as pd
import numpy as np
import hashlib


def infer_category(url: str) -> str:
    """
    Infer product category from product URL keywords
    """
    if not isinstance(url, str):
        return "Other"

    url = url.lower()

    if any(k in url for k in ["phone", "laptop", "tablet", "electronics", "tv"]):
        return "Electronics"
    elif any(k in url for k in ["fashion", "clothing", "shoe", "dress"]):
        return "Fashion"
    elif any(k in url for k in ["beauty", "makeup", "cosmetic"]):
        return "Beauty"
    elif any(k in url for k in ["home", "kitchen", "furniture"]):
        return "Home"
    elif any(k in url for k in ["grocery", "food"]):
        return "Groceries"
    else:
        return "Other"


def _make_product_id(name: str, url: str) -> str:
    """
    Create stable product ID using name + URL hash
    """
    base = f"{name}|{url}".encode("utf-8", errors="ignore")
    return hashlib.sha256(base).hexdigest()[:16]


def validate_and_clean(df_raw: pd.DataFrame) -> pd.DataFrame:
    """
    Validate, clean, enrich and standardize Jumia scraped data
    """
    df = df_raw.copy()

    # Drop completely empty rows
    df = df.dropna(how="all")

    # Validate required columns
    required_cols = ["product_name", "price_raw", "scrape_date"]
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")

    # Clean product names
    df["product_name"] = df["product_name"].astype(str).str.strip()
    df = df[(df["product_name"] != "") & (df["product_name"] != "None")]

    # Clean price text → numeric
    df["price_text"] = (
        df["price_raw"]
        .astype(str)
        .str.replace("KSh", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )

    df["price"] = pd.to_numeric(df["price_text"], errors="coerce")

    # Drop invalid prices
    df = df.dropna(subset=["price"])
    df = df[df["price"] > 0]

    # Ensure product_url exists
    if "product_url" not in df.columns:
        df["product_url"] = None

    # Create stable product_id
    df["product_id"] = [
        _make_product_id(n, u if isinstance(u, str) else "")
        for n, u in zip(df["product_name"], df["product_url"])
    ]

    # Infer category
    df["category"] = df["product_url"].apply(infer_category)

    # Remove duplicates within same scrape
    df = df.drop_duplicates(subset=["scrape_date", "product_id"])

    # Final clean dataset
    final_columns = [
        "scrape_date",
        "product_id",
        "product_name",
        "category",
        "price",
        "price_raw",
        "rating_raw",
        "product_url",
    ]

    return df[final_columns].reset_index(drop=True)
