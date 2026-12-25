# Adidas US sales: the $900 million that wasn't

The sales file says $899.9 million. Price × units says $120.2 million. This project finds the error, corrects it and shows how it changes the answer.

![Dashboard](images/dashboard.png)

> Practice project on a public dataset. Not official Adidas data.

**Interactive version:** download [`dashboard.html`](dashboard.html) and open it in a browser. Click any bar to filter.

## What the data shows

**The totals are wrong in 40% of rows.** In 3,886 of 9,648 rows, total sales is exactly ten times price × units. In every other row it matches.

**The error changes the decision, not just the total.**

| Sales method | Share as supplied | Share corrected | Margin |
|---|---|---|---|
| Online | 27.5% | **37.4%** | 43.5% |
| Outlet | 32.8% | 32.9% | 37.7% |
| In-store | **39.6%** | 29.7% | 35.8% |

Someone using the original file would back in-store. Online is actually the largest, and it has the best margin.

**2020 and 2021 can't be compared.** Sales look four times higher in 2021, but the file covers 9 states in 2020 and 46 in 2021.

## Recommendations

- Ask whoever owns the data which column is right before anyone uses it.
- If price and units are right, look at growing online first, because it leads on both sales and margin.
- Compare years only after the 2020 coverage gap is explained.

## Limits

- The correction assumes price and units are right and the total is wrong. The rows can't prove that by themselves. In-store rows already show more units than matching online rows, which makes missing units less likely.
- Profit is recalculated with the margin given in the file.

## Files

| Path | What it is |
|---|---|
| [`analysis.py`](analysis.py) | Checks, correction, analysis and dashboard |
| [`data/`](data) | The file as supplied |
| [`results/`](results) | Summary tables, corrected and as supplied |
| [`old-power-bi/`](old-power-bi) | The first Power BI version. It uses the uncorrected totals |

Run it: `pip install -r requirements.txt`, then `python analysis.py`

**Tools:** Python (pandas), HTML/JavaScript dashboard, Power BI (first version)
