import pandas as pd


def save_report(summary: pd.DataFrame, products: pd.DataFrame, filename="sales_report.xlsx"):
    with pd.ExcelWriter(filename) as writer:
        summary.to_excel(writer, sheet_name="summary", index=False)
        products.to_excel(writer, sheet_name="by_product", index=False)

    print(f"Report saved: {filename}")
