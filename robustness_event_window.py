"""Exploratory robustness check: QLIKE vs HAR-X excluding the June 2024 election window.
Usage: python robustness_event_window.py <folder with forecasts_var_h{1,5,22}.csv>
"""
import sys, numpy as np, pandas as pd
from scipy import stats
folder = sys.argv[1] if len(sys.argv) > 1 else "."
qlike = lambda y, f: y / f - np.log(y / f) - 1
def dm(d, h):
    d = np.asarray(d, float); T = len(d); dbar = d.mean()
    bw = max(h - 1, int(np.floor(4 * (T / 100) ** (2 / 9)))); e = d - dbar; lr = np.mean(e * e)
    for k in range(1, bw + 1): lr += 2 * (1 - k / (bw + 1)) * np.mean(e[k:] * e[:-k])
    s = dbar / np.sqrt(lr / T) * np.sqrt((T + 1 - 2 * h + h * (h - 1) / T) / T)  # HLN
    return dbar, 2 * (1 - stats.t.cdf(abs(s), T - 1))
ev = pd.Timestamp("2024-06-04")
for h in (1, 5, 22):
    f = pd.read_csv(f"{folder}/forecasts_var_h{h}.csv", index_col=0, parse_dates=True); y = f["realised_var"].values
    pos = f.index.get_indexer([ev], method="nearest")[0]
    mask = np.ones(len(f), bool); mask[max(0, pos - 22 - h):pos + 23] = False
    Lx = qlike(y, f["HAR-X"].values); print(f"\nh={h}: {mask.sum()} origins kept")
    for m in ["HAR-X", "Hybrid EGARCH-LSTM", "LSTM", "XGBoost", "Hybrid EGARCH-XGBoost", "GARCH(1,1)-N (scaled)", "HAR"]:
        L = qlike(y, f[m].values); d, p = (0, np.nan) if m == "HAR-X" else dm((L - Lx)[mask], h)
        print(f"  {m:26s} QLIKE {L[mask].mean():.4f}  diff {d:+.4f}  raw p {p:.3f}")
