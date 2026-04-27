# 📊 Excel Sales Report Automation (Python)

## 📌 Overview

This project automates the processing of raw sales data from Excel files.  
It performs data cleaning, calculates key business metrics, and generates a structured Excel report.

The goal is to replace manual Excel work with an automated Python pipeline.

---

## ⚙️ Features

- Loads raw sales data from Excel
- Cleans inconsistent and incomplete data
- Handles missing values and invalid dates
- Calculates key metrics:
  - Revenue
  - Number of orders
  - Average order value
- Aggregates data by:
  - Month
  - Product
- Exports results to a multi-sheet Excel report

---

## 📥 Input Data Format

The input file (`sales_raw.xlsx`) should contain the following columns:

| date | product | price | quantity |
|------|--------|-------|----------|

### ⚠️ Data issues handled:
- Missing values
- Invalid dates
- Incorrect formats (e.g. `1/2/2024`, `invalid`)
- Empty cells

---

## 📤 Output

The script generates an Excel file (`report.xlsx`) with:

### Sheet 1: `summary`
Monthly aggregated metrics:

| month | revenue | orders | avg_check |

---

### Sheet 2: `by_product`
Product-level performance:

| product | total_sales | revenue |

---

## 🚀 How to Run

```bash
pip install -r requirements.txt
python main.py --input sales_raw.xlsx --output report.xlsx
