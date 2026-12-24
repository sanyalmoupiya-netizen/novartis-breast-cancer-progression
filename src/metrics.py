"""Competition metric helpers; verify exact target semantics against official documentation."""
import numpy as np
from lifelines.utils import concordance_index

def c_index_from_risk(time, event, risk) -> float:
    """Concordance index where larger risk means earlier event.

    lifelines concordance_index expects larger predicted scores to indicate
    longer survival, so negate risk before passing it.
    """
    time = np.asarray(time)
    event = np.asarray(event).astype(bool)
    risk = np.asarray(risk, dtype=float)
    if not (len(time) == len(event) == len(risk)):
        raise ValueError("time, event, and risk must have equal lengths")
    if not np.isfinite(risk).all():
        raise ValueError("risk contains non-finite values")
    return float(concordance_index(time, -risk, event_observed=event))

def weighted_stratified_c_index(frame, time_col, event_col, risk_col, strata_col) -> float:
    """Equal-weight mean C-index across observed strata.

    Confirm the competition's precise handling of strata and edge cases before
    using this as the final leaderboard-matching implementation.
    """
    scores = []
    for _, group in frame.groupby(strata_col, dropna=False):
        scores.append(c_index_from_risk(
            group[time_col], group[event_col], group[risk_col]
        ))
    if not scores:
        raise ValueError("No strata found")
    return float(np.mean(scores))
