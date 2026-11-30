try:
    import pandas as pd
except ModuleNotFoundError as exc:
    raise ModuleNotFoundError(
        "Pandas is required. Install it with: py -m pip install pandas"
    ) from exc

print("\n---Exercise 1---")

df = pd.read_csv("data/messy_sales.csv")

print(df.info())
print(df.isnull().sum())

# Data Quality Issues:
# 1. Unit Price is text, not a number because of the "$" and commas.
# 2. Order Date is text, not a date, and some values are junk like "TBD".
# 3. Quantity Sold is a float but it should be a whole number (int).

print("\n---Exercise 2---")

df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print(df.columns.tolist())

print("\n---Exercise 3---")

print("Shape before:", df.shape)

# quantity_sold has only a few blanks so I filled them with the average.
# order_id and order_date are essential so rows missing those are dropped.

df["quantity_sold"] = df["quantity_sold"].fillna(
    df["quantity_sold"].mean()
)

df = df.dropna(subset=["order_id", "order_date"])

print("Shape after:", df.shape)
print(df.head())

print("\n---Exercise 4---")

df["order_date"] = pd.to_datetime(
    df["order_date"],
    errors="coerce"
)

print(
    "Dates that became NaT:",
    df["order_date"].isnull().sum()
)

df["unit_price"] = df["unit_price"].str.replace("$", "")
df["unit_price"] = df["unit_price"].str.replace(",", "")
df["unit_price"] = df["unit_price"].astype(float)

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)

print(df.dtypes)

print("\n---Exercise 5---")

print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)

print("\n---Exercise 6---")

print(df.describe())

# Suspicious Statistics:
# 1. quantity_sold max is 9999, but median is about 3.
#    9999 is probably a placeholder/error rather than a real order.
# 2. unit_price and revenue have negative minimums.
#    These could represent returns/refunds.

df = df[df["quantity_sold"] != 9999]

print("Shape after dropping 9999 rows:", df.shape)

print("\n---Exercise 7---")

df.to_csv("data/clean_sales.csv", index=False)

check = pd.read_csv("data/clean_sales.csv")
print(check.info())

check = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

print(check.info())