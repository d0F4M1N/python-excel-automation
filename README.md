# Excel Sales Report Automation (Python)

##  Description
This project processes raw sales data from Excel, cleans it, calculates business metrics, and generates a structured report.

---

##  Features
- Data cleaning (missing values, invalid dates)
- Revenue calculation
- Monthly aggregation
- Product-level analytics
- Excel report generation (multi-sheet)

---

##  Input Data
Raw Excel file with columns:
- date
- product
- price
- quantity

Data may contain:
- missing values
- invalid dates
- inconsistent formats

---

##  Output
Generated Excel report:
- Summary (monthly revenue, orders, avg check)
- Product analytics

---

## How to run

```bash
pip install -r requirements.txt
python main.py