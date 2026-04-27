import argparse
import pandas as pd
from processor import clean_data, add_metrics, create_summary, create_product_report
from storage import save_report


def main():
    parser = argparse.ArgumentParser(description="Excel report automation")

    parser.add_argument("--input", type=str, default="sales_raw.xlsx")
    parser.add_argument("--output", type=str, default="sales_report.xlsx")

    args = parser.parse_args()

    df = pd.read_excel(args.input)

    df = clean_data(df)
    df = add_metrics(df)

    summary = create_summary(df)
    products = create_product_report(df)

    save_report(summary, products, args.output)

    print("Done")


if __name__ == "__main__":
    main()
