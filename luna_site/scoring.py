"""Transparent multi-criteria ranking for candidate lunar sites."""
from __future__ import annotations
import pandas as pd

REQUIRED_COLUMNS = [
    "site_name", "latitude_deg", "longitude_deg",
    "sunlight_hours_per_day", "slope_deg",
    "ice_evidence_score", "hazard_clearance_km"
]
DEFAULT_WEIGHTS = {"sunlight": 25, "slope": 25, "ice": 25, "hazard": 25}

def _minmax(series: pd.Series, higher_is_better: bool = True) -> pd.Series:
    values = pd.to_numeric(series, errors="raise").astype(float)
    lo, hi = values.min(), values.max()
    if hi == lo:
        return pd.Series(50.0, index=series.index)
    scaled = (values - lo) / (hi - lo) * 100.0
    return scaled if higher_is_better else 100.0 - scaled

def rank_sites(data: pd.DataFrame, weights: dict | None = None) -> pd.DataFrame:
    """Return candidate sites ranked by weighted normalized criteria.

    Input units:
      sunlight_hours_per_day: hours/day (0–24)
      slope_deg: degrees
      ice_evidence_score: user-defined 0–100 evidence indicator
      hazard_clearance_km: km to nearest mapped hazard
    """
    missing = [c for c in REQUIRED_COLUMNS if c not in data.columns]
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")
    if data.empty:
        raise ValueError("Dataset contains no candidate sites.")
    df = data.copy()
    numeric = REQUIRED_COLUMNS[1:]
    for col in numeric:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    if df[numeric].isna().any().any():
        raise ValueError("Numeric columns contain missing or non-numeric values.")
    if not df["sunlight_hours_per_day"].between(0, 24).all():
        raise ValueError("Sunlight values must be between 0 and 24 hours/day.")
    if (df["slope_deg"] < 0).any() or (df["hazard_clearance_km"] < 0).any():
        raise ValueError("Slope and hazard clearance cannot be negative.")
    if not df["ice_evidence_score"].between(0, 100).all():
        raise ValueError("ice_evidence_score must be between 0 and 100.")
    if not df["latitude_deg"].between(-90, 90).all() or not df["longitude_deg"].between(-180, 180).all():
        raise ValueError("Latitude/longitude are outside valid geographic ranges.")

    w = {**DEFAULT_WEIGHTS, **(weights or {})}
    keys = ["sunlight", "slope", "ice", "hazard"]
    vals = [max(0.0, float(w[k])) for k in keys]
    total = sum(vals)
    vals = [v / total for v in vals] if total else [0.25] * 4
    wn = dict(zip(keys, vals))

    df["sunlight_score"] = _minmax(df["sunlight_hours_per_day"], True)
    df["slope_score"] = _minmax(df["slope_deg"], False)
    df["ice_score"] = _minmax(df["ice_evidence_score"], True)
    df["hazard_score"] = _minmax(df["hazard_clearance_km"], True)

    df["sunlight_component"] = df["sunlight_score"] * wn["sunlight"]
    df["slope_component"] = df["slope_score"] * wn["slope"]
    df["ice_component"] = df["ice_score"] * wn["ice"]
    df["hazard_component"] = df["hazard_score"] * wn["hazard"]
    df["suitability_score"] = (
        df["sunlight_component"] + df["slope_component"] +
        df["ice_component"] + df["hazard_component"]
    ).round(2)
    df = df.sort_values(["suitability_score", "site_name"], ascending=[False, True]).reset_index(drop=True)
    df.insert(0, "rank", range(1, len(df) + 1))
    df["category"] = pd.cut(df["suitability_score"], [-0.01, 39.99, 69.99, 100],
                            labels=["Lower relative score", "Moderate relative score", "Higher relative score"])
    return df
