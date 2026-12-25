# Week 2 Findings: Feature Engineering and Baselines

## Features
- 63 features: {'Rolling': 21, 'Calendar': 15, 'Lag': 14, 'Promo/Price': 11, 'Identifier': 2}.
- Rows with every feature available: 70,100 of 73,100 (from 2022-01-31).
- Leakage tests passed (perturbation, lag identity, manual rolling check).
- Same-day price, discount and promotion are usable only if planned in advance (to be confirmed).

## Split plan
- train: 2022-01-01 to 2023-06-30; validation: 2023-07-01 to 2023-09-30; test: 2023-10-01 to 2024-01-01.
- 4 rolling-origin folds of 28 days inside train + validation.

## Baselines (store-product-day level)
- Best on validation: train_mean_per_series (WAPE 65.3%; test 64.6%).
- Naive previous day: validation 88.7%, test 87.3%.
- Seasonal naive (7 days): validation 87.0%, test 87.0%.
- Frozen training mean per series: validation 65.3%, test 64.6%.
- Total-daily WAPE of the best baseline on test: 5.8%.
- Supplied Demand Forecast (leaky, not a baseline): WAPE 6.1% on test.
