"""
Cleans the raw EpicCollect5 export (roundUpData.csv) into the flat
processedTreeData.csv the report reads, and writes summary stats used by
the Method page's data-quality claims.

Expects the frozen EpicCollect5 form fields documented in
epicollect5/form-definition.md. If a new instance's export uses different
column names, update COLUMN_RENAMES below to match the actual export.
"""
import pandas as pd
import yaml

RAW_PATH = "roundUpData.csv"
PROCESSED_PATH = "processedTreeData.csv"
STATS_PATH = "processing_stats.yml"

COLUMNS_TO_DROP = [
    "title",
    "ec5_uuid",
    "uploaded_at",
    "accuracy_6_Location",
    "4_Photo",
    "UTM_Northing_6_Location",
    "UTM_Easting_6_Location",
    "UTM_Zone_6_Location",
    # EpicCollect5 emits a "*_Original_*" twin for any field whose type was
    # changed mid-season. Here the Park Location dropdown was re-coded
    # (RH-P/RD-n/WRP-xx -> the finer site codes) and Tree ID went from a bare
    # number to the composite <SITE>-<NNN>-<YEAR> form. The refined columns
    # (2_Park_Location, 3_Tree_ID) are authoritative; the originals are dropped.
    "2_Original_Park_Location",
    "3_Original_Tree_ID",
]

COLUMN_RENAMES = {
    "created_at": "Survey Date",
    "1_Surveyor_Name": "Surveyor Name",
    "lat_6_Location": "Latitude",
    "long_6_Location": "Longitude",
    "2_Park_Location": "Site",
    "3_Tree_ID": "Tree ID",
    "7_Diameter_at_Breast": "DBH",
    "5_Tree_Height_ft": "Tree Height",
    "8_Tree_Spread_tip_to": "Spread 1",
    "9_Tree_Spread_tip_to": "Spread 2",
    "10_Tree_Condition": "Tree Condition",
    "14_Notes_eg_mushroom": "Notes",
    "13_Tree_Species": "Species",
    "11_Multibranch": "Multi-branch?",
    "12_Estimates": "Estimated?",
}


def process(raw: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    total_raw_rows = len(raw)
    duplicate_count = int(raw.duplicated().sum())
    raw = raw.drop_duplicates()

    trees = raw.drop(columns=COLUMNS_TO_DROP)
    trees = trees.rename(columns=COLUMN_RENAMES)

    trees["Average Spread"] = trees[["Spread 1", "Spread 2"]].mean(axis=1)

    # --- 2026 Rittenhouse/Redd form reconciliation -------------------------
    # This season's EpicCollect5 project predates the frozen form's
    # "Type of Significant Tree" question, so the column does not exist in the
    # export. Per the client's instruction for this instance, every surveyed
    # tree is recorded as a large mature tree. (Consistent with the data: 361
    # of 387 measured trees have DBH >= 20 in, the report's own large-mature
    # threshold.) This is a reporting decision, not a field observation --
    # method.qmd states it explicitly.
    trees["Type of Significant Trees"] = "Large mature tree"

    # Per the survey team: surveyors recorded Multi-branch? only when a tree
    # WAS multi-branch or was explicitly checked and was not. A blank means the
    # tree is not multi-branch, so blanks resolve to "No".
    trees["Multi-branch?"] = trees["Multi-branch?"].fillna("No")

    # This form asks WHICH measurements were estimated (a multi-select:
    # "Spread Sample 1", "Spread Sample 2", "Tree Height") rather than the
    # frozen form's Yes/No. Any selection at all means the entry carries an
    # estimated measurement; the detail is preserved in "Estimated Fields".
    trees["Estimated Fields"] = trees["Estimated?"].fillna("")
    trees["Estimated?"] = trees["Estimated Fields"].apply(
        lambda v: "Yes" if str(v).strip() else "No"
    )

    stats = {
        "total_raw_rows": total_raw_rows,
        "duplicate_rows_removed": duplicate_count,
        "rows_missing_notes": int(trees["Notes"].isna().sum()),
        "rows_flagged_estimated": int((trees["Estimated?"] == "Yes").sum()),
    }
    return trees, stats


if __name__ == "__main__":
    raw = pd.read_csv(RAW_PATH)
    trees, stats = process(raw)
    trees.to_csv(PROCESSED_PATH, index=False)
    with open(STATS_PATH, "w") as f:
        yaml.safe_dump(stats, f)
    print(f"Wrote {len(trees)} rows to {PROCESSED_PATH}")
    print(f"Wrote stats to {STATS_PATH}: {stats}")
