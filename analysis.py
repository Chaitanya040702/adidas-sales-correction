"""Check, correct and analyse the Adidas US sales file, then build dashboard.html."""
from pathlib import Path

import numpy as np
import pandas as pd

from dashboard import build

ROOT = Path(__file__).parent

df = pd.read_excel(ROOT / "data/adidas_us_sales.xlsx")
df["Sales"] = df["Price per Unit"] * df["Units Sold"]          # recalculated
df["Profit"] = df["Sales"] * df["Operating Margin"]
df["Reported"] = df["Total Sales"]                             # as supplied
df["Ten times"] = (df["Sales"] > 0) & np.isclose(df["Reported"], 10 * df["Sales"])
assert (df["Ten times"] | np.isclose(df["Reported"], df["Sales"])).all()  # every row is exactly 1x or 10x

months = pd.period_range(df["Invoice Date"].min(), df["Invoice Date"].max(), freq="M").strftime("%b %Y")
df["Month"] = pd.Categorical(df["Invoice Date"].dt.strftime("%b %Y"), categories=months)
df["Year"] = df["Invoice Date"].dt.year.astype(str)


def summary(col):
    g = df.groupby(col, observed=True)[["Sales", "Profit", "Reported", "Units Sold"]].sum()
    g["Margin %"] = 100 * g["Profit"] / g["Sales"]
    g["Share %"] = 100 * g["Sales"] / g["Sales"].sum()
    g["Share % as supplied"] = 100 * g["Reported"] / g["Reported"].sum()
    return g.sort_values("Sales", ascending=False).round(1)


for col in ["Sales Method", "Region", "Product", "Retailer", "State"]:
    summary(col).to_csv(ROOT / f"results/by_{col.lower().replace(' ', '_')}.csv")
print(summary("Sales Method").to_string())
print(df[["Reported", "Sales", "Profit"]].sum(), df["Ten times"].sum(), df.groupby("Year")["State"].nunique())

build(df, ["Year", "Region", "Retailer", "Product", "Sales Method", "State", "Month"], ["Sales", "Profit", "Reported", "Units Sold"], {
    "title": "Adidas US sales, corrected", "currency": "$",
    "sub": "Public practice dataset, 2020 to 2021. Sales are recalculated as price × units, because 40% of rows in the file are overstated ten times. Click any bar to filter.",
    "filters": ["Year", "Region", "Retailer", "Product", "Sales Method"],
    "kpis": [{"label": "Sales, corrected", "f": "money", "m": ["Sales"]}, {"label": "Sales as supplied", "f": "money", "m": ["Reported"]},
             {"label": "Operating profit, corrected", "f": "money", "m": ["Profit"]}, {"label": "Operating margin", "f": "pct", "m": ["Profit", "Sales"]},
             {"label": "Units sold", "f": "int", "m": ["Units Sold"]}],
    "charts": [{"type": "line", "dim": "Month", "title": "Sales by month", "f": "money", "m": ["Sales"], "w": 4, "hint": "The jump in 2021 is wider coverage: 9 states in 2020, 46 in 2021."},
               {"type": "bar", "dim": "Sales Method", "title": "Sales by method", "f": "money", "m": ["Sales"], "w": 2},
               {"type": "bar", "dim": "Product", "title": "Sales by product", "f": "money", "m": ["Sales"], "w": 3},
               {"type": "bar", "dim": "Retailer", "title": "Sales by retailer", "f": "money", "m": ["Sales"], "w": 3},
               {"type": "bar", "dim": "Region", "title": "Sales by region", "f": "money", "m": ["Sales"], "w": 2},
               {"type": "bar", "dim": "State", "title": "Top states by sales", "f": "money", "m": ["Sales"], "w": 2, "top": 8},
               {"type": "bar", "dim": "Region", "title": "Operating margin by region", "f": "pct", "m": ["Profit", "Sales"], "w": 2}],
    "findings": ["The file reports $899.9M of sales. Price × units gives $120.2M. In 3,886 of 9,648 rows the total is exactly ten times too high.",
                 "The correction changes the answer. As supplied, in-store looks biggest (40%). Corrected, online is biggest (37%) and in-store is smallest (30%).",
                 "Online also has the best margin: 43.5%, against 37.7% in outlets and 35.8% in-store.",
                 "Men's Street Footwear is the top product: 23% of sales with a 42% margin.",
                 "2020 and 2021 can't be compared for growth. The file covers 9 states in 2020 and 46 in 2021."]}, ROOT / "dashboard.html")
