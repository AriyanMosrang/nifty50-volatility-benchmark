# Nifty 50 Volatility Forecasting Benchmark (2010–2026)

Reproducible empirical pipeline benchmarking classical econometric models (EWMA, GARCH(1,1)-N, EGARCH(1,1)-$t$, GJR-GARCH(1,1)-$t$), QLIKE-estimated realized volatility regressions (HAR, HAR-X), and five-seed machine learning / deep learning ensembles (XGBoost, PyTorch LSTM, and Hybrid EGARCH–ML/DL) on daily Nifty 50 Garman–Klass volatility across 1-, 5-, and 22-day horizons.

**Working Paper (SSRN):** [Are Hybrid Econometric–Deep Learning Models Necessary When Forecasts Are Loss-Matched? Evidence from the Nifty 50](https://github.com/AriyanMosrang/nifty50-volatility-benchmark) *(replace with your live SSRN abstract URL once approved)*

## Repository Structure

```
├── Nifty50_Volatility_Benchmark_v2.ipynb   # Main Colab/Jupyter notebook (data fetch, all horizons & tests)
├── main.tex                                # LaTeX source for the working paper
├── nifty_vix_snapshot.csv                  # Frozen Nifty 50 & India VIX dataset (2010-01-04 to 2026-11-27)
├── results/
│   ├── table1_descriptives.csv             # Sample summary statistics & pre-tests
│   ├── table3_scorecard_h{1,5,22}.csv      # Out-of-sample RMSE, MAE, QLIKE, DM & MCS p-values
│   ├── table4_pairwise_h{1,5,22}.csv       # Pairwise HAC Diebold–Mariano tests (17-test Holm family)
│   ├── table5_ablation_h{1,5,22}.csv       # Feature group ablation QLIKE scores
│   ├── table6_ablation_tests_h{1,5,22}.csv # Incremental ablation significance tests
│   ├── forecasts_var_h{1,5,22}.csv         # Out-of-sample variance forecasts (2023–2026)
│   └── fig_oos_h{1,5,22}.pdf               # Out-of-sample volatility forecast plots
└── README.md
```

## Dataset & Exact Reproducibility

The frozen dataset `nifty_vix_snapshot.csv` spans **January 4, 2010 to November 27, 2026** ($4{,}134$ raw trading days; $N = 4{,}112$ clean observations after 22-day rolling feature initialization) for the Nifty 50 Index (`^NSEI`) and India VIX (`^INDIAVIX`).

* **SHA-256 Checksum:** `d9404efbf18950965a4c9a5ff6db49d3f8226262c0ab435e7514ac99d516ac15`
* **Replication:** Running `Nifty50_Volatility_Benchmark_v2.ipynb` validates `nifty_vix_snapshot.csv` against this checksum (or re-fetches the historical series directly) and reproduces every table, statistical test, and figure in `results/`.

### Data Attribution & Licensing Disclaimer
* **Code & Outputs:** All original Python/Jupyter code, LaTeX source files, and processed model output tables in this repository are released for academic and research use.
* **Market Data:** `nifty_vix_snapshot.csv` contains historical daily index prices and India VIX observations retrieved from Yahoo Finance (originally sourced from the National Stock Exchange of India) and is archived solely for non-commercial academic verification and reproducibility. Underlying market data remains subject to the terms of use of the respective data providers.

## Key Empirical Findings

1. **Simple, Loss-Matched Models Are Hard to Beat:** Once HAR-X is estimated under exact QLIKE loss rather than OLS, no machine learning or deep learning model significantly outperforms HAR-X at any horizon ($h \in \{1, 5, 22\}$), and HAR-X ranks first outright at $h = 5$ ($\text{QLIKE} = 0.1404$, $\text{MCS } p = 1.0000$).
2. **India VIX Drives Significant Gains in Linear HAR-X:** Augmenting HAR with forward-looking India VIX yields statistically significant QLIKE reductions across all horizons ($p \le 0.025$ under a unified 17-test Holm family per horizon).
3. **No Significant Edge from Hybrid EGARCH Layering:** Adding an EGARCH(1,1)-$t$ feature yields no statistically significant improvement over standalone VIX-informed models once intraday volatility history is included ($p > 0.05$ after Holm correction across all horizons). At $h = 22$, EGARCH anchoring curbs upward variance bias in standalone LSTM (reducing mean forecast-to-realized variance ratio from $1.402$ to $1.086$) without outperforming HAR-X or XGBoost.

## Citation

If you use this code or benchmark in your research, please cite:

```bibtex
@techreport{mosrang2026nifty50,
  author      = {Mosrang, Ariyan},
  title       = {Are Hybrid Econometric--Deep Learning Models Necessary When Forecasts Are Loss-Matched? Evidence from the Nifty 50},
  institution = {Indian Institute of Technology Kanpur},
  year        = {2026},
  month       = {December},
  url         = {https://github.com/AriyanMosrang/nifty50-volatility-benchmark}
}
```