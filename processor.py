import pandas as pd


import pandas as pd


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.dropna(how="all")
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")

    df = df.dropna(subset=["date", "price", "quantity"])

    df["quantity"] = df["quantity"].astype(int)

    return df


def add_metrics(df: pd.DataFrame) -> pd.DataFrame:
    df['revenue'] = df['price'] * df['quantity']
    df['month'] = df['date'].dt.to_period('M').astype(str)
    return df


def create_summary(df: pd.DataFrame) -> pd.DataFrame:
    summary = df.groupby("month").agg(
        revenue=("revenue", "sum"),
        orders=("revenue", "count"),
    ).reset_index()

    summary["avg_check"] = summary["revenue"] / summary["orders"]

    all_months = pd.period_range(
        start=df["date"].min(),
        end=df["date"].max(),
        freq="M"
    ).astype(str)

    summary = summary.set_index("month").reindex(all_months).reset_index()
    summary = summary.rename(columns={"index": "month"})

    summary["revenue"] = summary["revenue"].fillna(0)
    summary["orders"] = summary["orders"].fillna(0)
    summary["avg_check"] = summary["avg_check"].fillna(0)

    return summary


def create_product_report(df: pd.DataFrame) -> pd.DataFrame:
    report = df.groupby('product').agg(total_sales=('quantity', 'sum'),
                                       revenue=('revenue', 'sum')).reset_index()

    return report
