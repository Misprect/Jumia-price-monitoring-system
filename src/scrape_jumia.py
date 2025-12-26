from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from datetime import datetime
import pandas as pd 

def scrape_jumia_all_products(pages: int = 5, sleep_seconds: int = 5) -> pd.DataFrame:
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    base_url = "https://www.jumia.co.ke/all-products/"
    scrape_date = datetime.now().strftime("%Y-%m-%d")

    rows = []

    try:
        for page in range(1, pages + 1):
            url = f"{base_url}?page={page}"
            print(f"[SCRAPE] Page {page}: {url}")
            driver.get(url)
            time.sleep(sleep_seconds)

            cards = driver.find_elements(By.CSS_SELECTOR, "article.prd")
            print(f"[SCRAPE] Products found: {len(cards)}")

            for card in cards:
                # Name
                try:
                    name = card.find_element(By.CSS_SELECTOR, "h3.name").text.strip()
                except:
                    name = None

                # Price
                try:
                    price = card.find_element(By.CSS_SELECTOR, "div.prc").text.strip()
                except:
                    price = None

                # Rating (often missing)
                try:
                    rating = card.find_element(By.CSS_SELECTOR, "div.stars").text.strip()
                except:
                    rating = None

                # Product URL (very useful for tracking)
                try:
                    product_url = card.find_element(By.CSS_SELECTOR, "a.core").get_attribute("href")
                except:
                    product_url = None

                rows.append({
                    "product_name": name,
                    "price_raw": price,
                    "rating_raw": rating,
                    "product_url": product_url,
                    "scrape_date": scrape_date,
                })
    finally:
        driver.quit()

    return pd.DataFrame(rows)

if __name__ == "__main__":
    df = scrape_jumia_all_products(pages = 6)
    print(df.head())