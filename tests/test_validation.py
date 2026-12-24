import pandas as pd
import pytest

from src.validation import assert_unique_patient_rows


def test_unique_patient_ids_pass():
    frame = pd.DataFrame({"patient_id": ["p1", "p2", "p3"]})
    assert_unique_patient_rows(frame, "patient_id")


def test_duplicate_patient_ids_fail():
    frame = pd.DataFrame({"patient_id": ["p1", "p2", "p1"]})
    with pytest.raises(ValueError, match="Repeated patient IDs"):
        assert_unique_patient_rows(frame, "patient_id")


def test_missing_patient_id_column_fails():
    with pytest.raises(KeyError, match="Missing patient ID"):
        assert_unique_patient_rows(pd.DataFrame({"id": [1]}), "patient_id")
