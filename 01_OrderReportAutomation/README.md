# Automated City-wise Revenue Summary

This Lambda function automatically processes daily order CSVs uploaded to S3.  
It calculates total revenue per city (`quantity × price`) and saves a summary CSV back to S3 in the `reports/` folder.

---

## How it works

- Upload CSV files to the `incoming/` folder in your S3 bucket
- Lambda triggers automatically
- Calculates revenue per order
- Aggregates total revenue by city and sorts descending
- Saves output as `reports/<filename>_<YYYY-MM-DD>.csv`

---

## CSV Format

**Input CSV** must have:

`order_id, customer_name, product, category, quantity, price, city, order_date`

**Output CSV** contains:

`city, total_revenue`

---

## Setup

1. Create Lambda function (Python 3.11)  
2. Attach IAM role with `s3:GetObject`, `s3:PutObject`, `s3:ListBucket`  
3. Add S3 trigger on `incoming/` folder  

Upload a CSV and the report will appear in `reports/`.
