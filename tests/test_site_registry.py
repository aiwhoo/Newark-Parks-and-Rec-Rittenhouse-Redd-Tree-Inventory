# tests/test_site_registry.py
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from site_registry import (
    find_unregistered_codes,
    find_unused_codes,
    load_registry,
    registry_to_frame,
)

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_load_registry_has_corridor_and_twelve_sites():
    registry = load_registry()

    assert registry["corridor_name"] == "Redd Trail"
    assert len(registry["sites"]) == 12


def test_registry_matches_processed_tree_data_site_codes():
    trees = pd.read_csv(REPO_ROOT / "data" / "processedTreeData.csv")
    registry = load_registry()

    assert find_unregistered_codes(trees["Site"].unique(), registry) == []
    assert find_unused_codes(trees["Site"].unique(), registry) == []


def test_find_unregistered_codes_flags_missing_entries():
    registry = {"sites": [{"code": "A", "display_name": "A", "type": "park"}]}

    assert find_unregistered_codes(["A", "B"], registry) == ["B"]


def test_registry_to_frame_has_expected_columns():
    registry = {"sites": [{"code": "A", "display_name": "A Park", "type": "park"}]}

    frame = registry_to_frame(registry)

    assert list(frame.columns) == ["code", "display_name", "type"]
