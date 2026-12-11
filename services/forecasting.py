import numpy as np
from sklearn.ensemble import RandomForestRegressor
from .feature_engineering import build_features, chrono_split
HORIZONS = (3, 7, 30, 60); MIN_OBS = 120
def mae(y, p): return float(np.mean(np.abs(np.array(y) - np.array(p))))
def rmse(y, p): return float(np.sqrt(np.mean((np.array(y) - np.array(p)) ** 2)))
def wape(y, p):
    y = np.array(y); d = np.sum(np.abs(y)); return float(np.sum(np.abs(y - np.array(p))) / d) if d else None
def evaluate_series(df, horizon):
    if horizon not in HORIZONS: raise ValueError("horizon must be one of 3, 7, 30 or 60")
    f = build_features(df, horizon)
    if f["price"].notna().sum() < MIN_OBS:
        return {"supported": False, "reason": "Not enough historical data to generate a validated forecast for this market and crop."}
    X = [c for c in f.columns if c not in ("target", "price")]
    tr, va, te = [p.dropna(subset=X + ["target"]) for p in chrono_split(f)]
    if min(len(tr), len(va), len(te)) < 10:
        return {"supported": False, "reason": "Too few usable observations after handling date gaps."}
    rf = RandomForestRegressor(200, random_state=0, min_samples_leaf=3).fit(tr[X], tr["target"])
    cands = {"naive": lambda d: d["price"].values, "moving_avg_7": lambda d: d["rmean_7"].values,
             "random_forest": lambda d: rf.predict(d[X])}
    val = {k: rmse(va["target"], fn(va)) for k, fn in cands.items()}
    best = min(val, key=val.get); p = cands[best](te)
    return {"supported": True, "model": best, "horizon": horizon, "validation_rmse": val,
            "test_mae": mae(te["target"], p), "test_rmse": rmse(te["target"], p), "test_wape": wape(te["target"], p),
            "test_period": [str(te.index.min().date()), str(te.index.max().date())]}

import pandas as pd
def train_and_forecast(df, horizon):
    """Fit chosen model on all labelled rows, predict from the latest observation. Returns forecast + empirical +/-1.64*test RMSE band."""
    ev = evaluate_series(df, horizon)
    if not ev["supported"]: return ev
    f = build_features(df, horizon); X = [c for c in f.columns if c not in ("target", "price")]
    # Mandi reporting dates can be irregular. Forecast from the latest row with a complete feature vector.
    usable = f.dropna(subset=X)
    if usable.empty: return {"supported": False, "reason": "No recent observation has enough consecutive history to build forecast features."}
    last = usable.iloc[[-1]]; lab = f.dropna(subset=X + ["target"])
    if ev["model"] == "naive": y = float(last["price"].iloc[0])
    elif ev["model"] == "moving_avg_7": y = float(last["rmean_7"].iloc[0])
    else:
        m = RandomForestRegressor(200, random_state=0, min_samples_leaf=3).fit(lab[X], lab["target"])
        y = float(m.predict(last[X])[0])
    band = 1.64 * ev["test_rmse"]
    return {**ev, "forecast": y, "lower": y - band, "upper": y + band,
            "base_date": str(last.index[0].date()), "target_date": str((last.index[0] + pd.Timedelta(days=horizon)).date()),
            "interval_note": "Approximate empirical band (1.64 x held-out RMSE); not a guarantee."}
