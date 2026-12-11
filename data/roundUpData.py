"""
WARNING: Newark-specific staging script, not part of the new-instance flow.

Downloads this project's own Google Sheet export (hardcoded sheet_id below)
and overwrites roundUpData.csv. Do NOT run this for a new instance — it
will silently pull Newark's data and will destroy the frozen-contract
columns (12_Type_of_Significant_Tree, 13_Multi_branch, 14_Estimated) that
don't come from this legacy sheet. New instances should export directly
from EpicCollect5 and save the export as data/roundUpData.csv, per the
README's "Starting a new instance" checklist — this script is not part of
that flow.
"""
import pandas as pd
import numpy as np

sheet_id = "1CrADExohsLWq7vGZhaonv0nHoEUQfKkVnnjnETOM3Os"
url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv"

# Raw data
trees = pd.read_csv(url)

cols = [
    "6_Diameter_at_Breast",
    "7_Tree_Height_ft",
    "8_Tree_Spread_tip_to",
    "9_Tree_Spread_tip_to"
]

trees[cols] = np.ceil(trees[cols]).astype(int)

# Save the DataFrame to a CSV file
trees.to_csv("roundUpData.csv", index=False)