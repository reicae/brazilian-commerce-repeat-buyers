# Data

## Source
Brazilian E-Commerce Public Dataset by Olist
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

## Download Instructions
1. Download all 9 CSVs from the Kaggle link above.
2. Place them in `data/raw/` with these exact filenames:
   - olist_customers_dataset.csv
   - olist_orders_dataset.csv
   - olist_order_items_dataset.csv
   - olist_order_payments_dataset.csv
   - olist_order_reviews_dataset.csv
   - olist_products_dataset.csv
   - olist_sellers_dataset.csv
   - olist_geolocation_dataset.csv
   - product_category_name_translation.csv

## Folder Layout
- `data/raw/` — original Kaggle CSVs (not committed, see .gitignore)
- `data/processed/` — cleaned/merged outputs from notebooks (not committed)

## Cleaning Log
See `data/cleaning_log.md` for every cleaning decision