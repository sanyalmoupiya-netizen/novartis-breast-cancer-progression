import pytest

from src.metrics import c_index_from_risk, weighted_stratified_c_index


def test_c_index_perfect_risk_order():
    # Earlier event = higher risk.
    score = c_index_from_risk(
        time=[1, 2, 3, 4],
        event=[1, 1, 1, 1],
        risk=[4.0, 3.0, 2.0, 1.0],
    )
    assert score == pytest.approx(1.0)


def test_c_index_reverse_risk_order():
    score = c_index_from_risk(
        time=[1, 2, 3, 4],
        event=[1, 1, 1, 1],
        risk=[1.0, 2.0, 3.0, 4.0],
    )
    assert score == pytest.approx(0.0)


def test_c_index_rejects_length_mismatch():
    with pytest.raises(ValueError, match="equal lengths"):
        c_index_from_risk([1, 2], [1, 1], [0.2])


def test_weighted_metric_averages_strata_equally():
    import pandas as pd

    frame = pd.DataFrame(
        {
            "time": [1, 2, 3, 4, 1, 2, 3, 4],
            "event": [1] * 8,
            "risk": [4, 3, 2, 1, 1, 2, 3, 4],
            "study": ["A"] * 4 + ["B"] * 4,
        }
    )
    assert weighted_stratified_c_index(
        frame, "time", "event", "risk", "study"
    ) == pytest.approx(0.5)
