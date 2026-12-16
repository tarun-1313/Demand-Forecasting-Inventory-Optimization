# EDA Findings

## Overall demand
- 73,100 rows, 5 stores, 20 products, 731 days.
- Average total sales 13,646 units/day; year-over-year change -0.42%; no material trend.
- Units Sold per store-product-day: mean 136.5, median 107, max 499.

## Products
- Top: P0016 (508,472), P0020 (507,708), P0014 (507,622).
- Lowest: P0002 (487,827), P0008 (488,563), P0012 (491,670).
- Top-to-bottom gap only 4.2%.

## Stores
- Highest S003, lowest S001; gap 2.4%.

## Time patterns
- Weekend vs weekday -0.41% (p = 0.576).
- Highest weekday average: Tuesday; lowest: Monday.
- Calendar-season averages range 135.0 to 137.4.
- Largest autocorrelation over 30 lags: 0.116.

## Intermittency
- Zero-sales rows: 0.49%. Store-product classes: {'Erratic': 100}.
- Product-level classes: {'Smooth': 20}. No intermittent or lumpy products.

## Inventory
- Sales never exceed inventory; correlation 0.59.
- 5.11% of rows exceed 95% sell-through (possible, unconfirmed stockouts).
- Inventory does not roll forward from sales and orders.

## Price and promotion
- Sales-price correlation 0.001; promotion lift -0.06%.

## Data quality
- No nulls or duplicates. Negative forecasts: 673.
- 20 of 20 products have several categories; 5 of 5 stores have several regions.
- Seasonality disagrees with the calendar on 74.8% of rows.
- Demand Forecast correlates 0.9969 with sales (suspected leakage).
- Patterns are consistent with synthetic data (inference, to be confirmed).

## Forecasting challenges
- High day-to-day noise with little visible predictive signal.
- Only two years of history.
- Unknown timing of inventory, price, weather and forecast fields.
- Sales may understate demand when stock is exhausted.
