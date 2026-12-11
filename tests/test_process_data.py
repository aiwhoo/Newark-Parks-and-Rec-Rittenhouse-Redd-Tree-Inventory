import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "data"))

from processData import process

REPO_ROOT = Path(__file__).resolve().parents[1]


def _load_raw():
    return pd.read_csv(REPO_ROOT / "data" / "roundUpData.csv")


def test_process_retains_previously_dropped_and_new_columns():
    trees, stats = process(_load_raw())

    for col in [
        "Species", "Surveyor Name", "Survey Date",
        "Type of Significant Trees", "Multi-branch?", "Estimated?",
    ]:
        assert col in trees.columns

    for col in ["title", "ec5_uuid", "uploaded_at", "5_Photo"]:
        assert col not in trees.columns


def test_process_matches_known_report_numbers():
    trees, stats = process(_load_raw())

    assert len(trees) == 388

    # The 2026 form had no "Type of Significant Tree" question, so every tree
    # is reported as large and mature -- see method.qmd.
    type_counts = trees["Type of Significant Trees"].value_counts()
    assert type_counts["Large mature tree"] == 388

    condition_counts = trees["Tree Condition"].value_counts()
    assert condition_counts["Good"] == 226
    assert condition_counts["Poor"] == 75
    assert condition_counts["Fair"] == 56
    assert condition_counts["Dead"] == 18
    assert condition_counts["Stump"] == 13

    assert stats["total_raw_rows"] == 388
    assert stats["duplicate_rows_removed"] == 0
    assert stats["rows_flagged_estimated"] == 58


def test_blank_multi_branch_resolves_to_no():
    """Surveyors left Multi-branch? blank for single-stem trees, so a blank
    means "No" rather than "unanswered"."""
    trees, _ = process(_load_raw())

    counts = trees["Multi-branch?"].value_counts()
    assert set(counts.index) == {"No", "Yes"}
    assert counts["No"] == 383
    assert counts["Yes"] == 5


def test_estimates_multiselect_collapses_to_yes_no():
    """The 2026 form records WHICH measurement was estimated; any selection
    means the entry carries an estimate, and the detail is preserved."""
    trees, _ = process(_load_raw())

    assert set(trees["Estimated?"].unique()) == {"Yes", "No"}
    assert (trees["Estimated?"] == "Yes").sum() == 58
    flagged = trees.loc[trees["Estimated?"] == "Yes", "Estimated Fields"]
    assert (flagged.str.strip() != "").all()
