import pandas as pd
def build_features(df, horizon):
    """Features use only data up to t; target is the price at t+horizon days. Gaps stay NaN (no interpolation)."""
    s = df.assign(arrival_date=pd.to_datetime(df.arrival_date)).sort_values("arrival_date").set_index("arrival_date")["modal_price"]
    s = s.groupby(level=0).mean().asfreq("D")
    f = pd.DataFrame({"price": s})
    for l in (1, 3, 7, 14): f[f"lag_{l}"] = s.shift(l)
    for w in (7, 14): f[f"rmean_{w}"] = s.rolling(w, min_periods=3).mean()
    f["rstd_7"] = s.rolling(7, min_periods=3).std()
    f["month"] = f.index.month; f["week"] = f.index.isocalendar().week.astype(int)
    f["target"] = s.shift(-horizon)
    return f.dropna(subset=["price"])
def chrono_split(f, train=0.6, val=0.2):
    n = len(f); a, b = int(n*train), int(n*(train+val))
    return f.iloc[:a], f.iloc[a:b], f.iloc[b:]
