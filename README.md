# Nifty 50 Volatility Forecasting Benchmark (2010–2026)

Reproducible empirical pipeline benchmarking classical econometric models (EWMA, GARCH, EGARCH-t, GJR-GARCH-t), realized volatility regressions (HAR, HAR-X), and QLIKE-trained machine learning / deep learning models (XGBoost, PyTorch LSTM, and Hybrid EGARCH-ML/DL) on daily Nifty 50 Garman–Klass volatility across 1-, 5-, and 22-day horizons. 

## Repository Structure

```text
├── Nifty50_Volatility_Benchmark_v2.ipynb   # Main Colab/Jupyter notebook (all horizons & tests)
├── nifty_vix_snapshot.csv                  # Frozen Yahoo Finance dataset (^NSEI & ^INDIAVIX, 2010–2026)
├── results/                                # Auto-generated outputs from the notebook
│   ├── table1_descriptives.csv             # Sample summary statistics & pre-tests
│   ├── table3_scorecard_h{1,5,22}.csv      # Out-of-sample RMSE, MAE, QLIKE, DM & MCS p-values
│   ├── table4_pairwise_h{1,5,22}.csv       # Pairwise HAC Diebold-Mariano tests (Holm-adjusted)
│   ├── table5_ablation_h{1,5,22}.csv       # Feature group ablation QLIKE scores
│   ├── table6_ablation_tests_h{1,5,22}.csv # Incremental ablation significance tests
│   ├── forecasts_var_h{1,5,22}.csv         # Out-of-sample variance forecasts (2023–2026)
│   └── fig_oos_h{1,5,22}.pdf               # Out-of-sample volatility forecast plots
└── README.md
