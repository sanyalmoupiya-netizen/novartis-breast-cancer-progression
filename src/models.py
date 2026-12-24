"""Baseline model constructors. Fit only after target and censoring semantics are verified."""
from lifelines import CoxPHFitter

def make_cox_model(penalizer: float = 0.1) -> CoxPHFitter:
    return CoxPHFitter(penalizer=penalizer)
