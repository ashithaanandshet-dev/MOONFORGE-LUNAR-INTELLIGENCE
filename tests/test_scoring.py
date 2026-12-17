import pandas as pd
import pytest
from luna_site.scoring import rank_sites

def sample():
    return pd.DataFrame([
        ["A", -89, 20, 20, 2, 80, 4],
        ["B", -88, 30, 10, 8, 20, 1],
    ], columns=["site_name", "latitude_deg", "longitude_deg",
                "sunlight_hours_per_day", "slope_deg",
                "ice_evidence_score", "hazard_clearance_km"])

def test_ranking_prefers_better_inputs():
    result = rank_sites(sample())
    assert result.iloc[0]["site_name"] == "A"
    assert result.iloc[0]["rank"] == 1

def test_scores_are_bounded():
    result = rank_sites(sample())
    assert result["suitability_score"].between(0, 100).all()

def test_missing_column_rejected():
    with pytest.raises(ValueError, match="Missing required"):
        rank_sites(pd.DataFrame({"site_name": ["A"]}))

def test_zero_weights_fall_back_to_equal():
    result = rank_sites(sample(), {"sunlight": 0, "slope": 0, "ice": 0, "hazard": 0})
    assert result["suitability_score"].between(0, 100).all()
