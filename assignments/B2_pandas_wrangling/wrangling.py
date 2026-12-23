"""Assignment B2: Pandas wrangling on the Bazaar Online shop data.

Twelve business questions. Each function receives the DataFrames it needs, loaded with
`load_shop` (dates already parsed). Revenue counts DELIVERED orders only; a line's revenue is
quantity * unit_price.

    uv run pytest -v
"""

from pathlib import Path

import pandas as pd

def load_shop(data_dir: Path = Path("data/shop")) -> dict[str, pd.DataFrame]:  # keep
    """Given to you."""
    return {
        "customers": pd.read_csv(data_dir / "customers.csv", parse_dates=["signup_date"]),
        "products": pd.read_csv(data_dir / "products.csv"),
        "orders": pd.read_csv(data_dir / "orders.csv", parse_dates=["order_date"]),
        "order_items": pd.read_csv(data_dir / "order_items.csv"),
    }


def _lines(orders: pd.DataFrame, items: pd.DataFrame) -> pd.DataFrame:  # keep
    """Given to you: every order line joined to its order, with a revenue column (all statuses)."""
    return items.assign(revenue=items["quantity"] * items["unit_price"]).merge(orders, on="order_id")


def payment_method_share(orders: pd.DataFrame) -> pd.Series:
    """% of DELIVERED orders paid with each method, rounded to 1, largest first."""
    delivered = orders[orders["status"]=="Delivered"]
    share = delivered["payment_method"].value_counts(normalize=True)*100
    return share.sort_values(ascending=False).round(1)


def average_order_value(orders: pd.DataFrame, items: pd.DataFrame) -> int:
    """Mean total of a delivered order, rounded to the nearest rupee (int)."""
    lines=_lines(orders,items)
    delivered = lines[lines["status"]=="Delivered"]
    return int(round(delivered.groupby("order_id")["revenue"].sum().mean()))


def aov_by_segment(orders: pd.DataFrame, items: pd.DataFrame, customers: pd.DataFrame) -> pd.Series:
    """Average delivered order value per customer segment, rounded to the nearest rupee, highest first."""
    lines = _lines(orders,items)
    delivered = lines[lines["status"]=="Delivered"]
    delivered=delivered.merge(customers,on="customer_id")
    order_total=delivered.groupby(["order_id","segment"])["revenue"].sum().reset_index()
    segment_avg=order_total.groupby("segment")["revenue"].mean()
    return segment_avg.sort_values(ascending=False).round(0)
def return_rate_by_category(orders: pd.DataFrame, items: pd.DataFrame, products: pd.DataFrame) -> pd.Series:
    """% of order LINES in each category whose order was Returned (out of all lines, any status),
    rounded to 1, highest first."""
    lines = _lines(orders,items)
    lines=lines.merge(products,on="product_id")
    returned = lines[lines["status"]=="Returned"]
    return_size=returned.groupby("category").size()
    total = lines.groupby("category").size()
    rate = (return_size/total)*100
    return rate.sort_values(ascending=False).round(1)



def repeat_customer_share(orders: pd.DataFrame) -> float:
    """Among customers with at least one delivered order, the % with two or more, rounded to 1."""
    delivered = orders[orders["status"]=="Delivered"]
    counts= delivered.groupby("customer_id").size()
    repeat = counts >=2
    percentage = (repeat.sum()/len(counts))*100
    return round(percentage,1)
def top_city_per_category(orders, items, products, customers) -> pd.DataFrame:
    """For each category, the city with the highest delivered revenue.

    Columns: category, city, revenue. One row per category, sorted by category A-Z, fresh index.
    Hint: groupby both, then sort and drop_duplicates("category"), or idxmax.
    """
    lines = _lines(orders,items)
    lines = lines.merge(products,on="product_id")
    lines = lines.merge(customers,on="customer_id")
    delivered = lines[lines["status"]=="Delivered"]
    delivered=delivered.groupby(["category","city"])["revenue"].sum()
    delivered=delivered.reset_index()
    delivered=delivered.sort_values("revenue",ascending=False)
    delivered=delivered.drop_duplicates('category')
    delivered=delivered.sort_values("category").reset_index(drop=True)
    return delivered
def first_order_month_counts(orders: pd.DataFrame) -> pd.Series:
    """How many customers placed their FIRST order (any status) in each month ("2025-01"...), in month order."""
    first_order=orders.groupby("customer_id")["order_date"].min()
    month = first_order.dt.strftime("%Y-%m")
    counts = month.value_counts()
    return counts.sort_index()

def sale_uplift(orders: pd.DataFrame, items: pd.DataFrame) -> float:
    """Average daily delivered revenue during the 11.11 sale (9-13 November 2025, inclusive) divided by
    the average daily delivered revenue in October 2025, rounded to 2."""
    # TODO: write your code here
    raise NotImplementedError


def discounted_line_share(items: pd.DataFrame, products: pd.DataFrame) -> float:
    """% of order lines sold below the product's list price, rounded to 1."""
    # TODO: write your code here
    raise NotImplementedError


def products_never_sold(items: pd.DataFrame, products: pd.DataFrame) -> list[str]:
    """Names of products that appear in no order line at all, sorted A-Z."""
    # TODO: write your code here
    raise NotImplementedError


def month_over_month_growth(orders: pd.DataFrame, items: pd.DataFrame) -> pd.Series:
    """% change in delivered revenue from each month to the next, rounded to 1, indexed by the later
    month ("2025-02"...). The first month has no previous month, so it is not included."""
    # TODO: write your code here
    raise NotImplementedError


def top_customers(orders, items, customers, n: int) -> pd.DataFrame:
    """The n customers with the most delivered revenue. Columns: rank (1..n), customer_id, name, city,
    revenue. Ties broken by customer_id. Fresh index."""
    # TODO: write your code here
    raise NotImplementedError
