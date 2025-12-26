---
# Jumia Price Monitoring & Analytics System

## Project Overview

The **Jumia Price Monitoring System** is an end-to-end **data acquisition, analytics, and monitoring pipeline** designed to track product prices on Jumia over time, detect price changes, analyze trends, and recommend deals.

This project goes beyond basic web scraping and demonstrates how **real-world data systems** are built, validated, stored, analyzed, and visualized — similar to workflows used by **data analysts, ML interns, and data engineers**.
---

## Problem Statement

E-commerce prices fluctuate frequently due to discounts, demand, and promotions.
Manually tracking price changes across categories is inefficient and error-prone.

This system automates:

- Daily price collection
- Data cleaning and validation
- Historical price tracking
- Time-series trend analysis
- Category-wise insights
- Deal recommendations

---

## System Architecture

```
Jumia Website
     ↓
[Data Acquisition]      → Selenium
     ↓
[Data Validation]       → Pandas rules
     ↓
[Clean Data Storage]    → CSV (Date-wise)
     ↓
[Historical Storage]    → Append-only dataset
     ↓
[Analytics Engine]      → Pandas + NumPy
     ↓
[Monitoring & Insights] → Price change + deals
     ↓
[Visualization]         → Matplotlib / Seaborn
```

---

## Key Features

### Web Scraping (Dynamic Content)

- Uses **Selenium** to scrape JavaScript-rendered pages
- Extracts:

  - Product name
  - Price
  - Rating
  - Product URL

- Supports pagination

---

### Data Validation & Cleaning

- Removes empty or invalid rows
- Converts raw price text to numeric values
- Handles missing prices safely
- Deduplicates products per scrape
- Generates **stable product IDs**
- Infers **product categories** automatically

---

### Category-Wise Tracking

Products are classified into:

- Electronics
- Fashion
- Beauty
- Home
- Groceries
- Other

This enables category-level analytics and comparisons.

---

### Date-Wise & Historical Storage

- Each run is tagged with `scrape_date`
- Clean data is appended to a historical dataset
- Enables **today vs yesterday** comparisons
- Fully reproducible and auditable

---

### Time-Series Price Analysis

- Category-wise average price trends
- Day-over-day price movements
- Foundation for future forecasting models

---

### Price Change Detection

- Compares today’s prices with yesterday’s prices
- Identifies:

  - Price drops
  - Price increases
  - Stable prices

---

### Deal Recommendation Engine

Automatically flags products as **deals** if:

- Today’s price is significantly lower than historical average
- Price drop exceeds a defined threshold

---

### Dashboard & Visualizations

Generated charts include:

- Price distribution histogram
- Top 10 most expensive products
- Category-wise price trend line chart

All figures are saved automatically for reporting.

---

## Project Structure

```
jumia-price-monitoring/
│
├── main.py
├── requirements.txt
├── README.md
│
├── src/
│   ├── scrape_jumia.py
│   ├── validate_clean.py
│   ├── storage.py
│   ├── analytics.py
│   ├── monitor_prices.py
│   ├── time_series_analysis.py
│   ├── deals.py
│   └── dashboard.py
│
├── data/
│   ├── raw/
│   ├── clean/
│   └── history/
│
├── reports/
│   ├── figures/
│   ├── top10_today.csv
│   ├── price_bins_today.csv
│   ├── category_summary_today.csv
│   ├── category_price_trend.csv
│   ├── price_changes_vs_yesterday.csv
│   └── deal_recommendations.csv
```

---

## Technologies Used

- **Python**
- **Selenium** – Dynamic web scraping
- **Pandas & NumPy** – Data cleaning and analytics
- **Matplotlib / Seaborn** – Visualization
- **CSV Storage** – Lightweight data persistence

---

## How to Run the Project

### 1.Create Environment

```bash
conda create -n jumia python=3.10
conda activate jumia
```

### 2.Install Dependencies

```bash
pip install -r requirements.txt
```

### 3.Run the Pipeline

```bash
python main.py
```

---

## Example Insights Generated

- Average price per category
- Daily price distribution
- Products with biggest price drops
- Category-wise inflation/deflation trends
- Recommended discounted products

---

## Intern-Level Learnings Demonstrated

- Data pipeline design
- Real-world data validation
- Time-series thinking
- Feature engineering (categories, IDs)
- Monitoring systems
- Analytical storytelling
- Production-ready project structuring

---

## Future Enhancements

- Automated daily scheduling (cron / Airflow)
- Database storage (PostgreSQL / MongoDB)
- Price forecasting using ML models
- Web dashboard (Streamlit / FastAPI)
- Alert system for major price drops

---

## Author

**Aryaman Jain**
Aspiring Data Scientist / ML Engineer

---
