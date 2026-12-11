# EpicCollect5 Form Definition (Frozen Contract)

This is the exact set of fields the EpicCollect5 project must have for
`data/processData.py` to work without modification. When starting a new
inventory instance, clone an EpicCollect5 project with these fields, in
this order, using the same field names — the numeric prefixes matter
because EpicCollect5 encodes field order into the exported column name.

If a new instance's EpicCollect5 project ends up with different numbering
(e.g. because a field was added or reordered), update
`COLUMN_RENAMES` in `data/processData.py` to match the actual export
header rather than renumbering the form.

| # | Field name | Type | Notes |
|---|---|---|---|
| 1 | Surveyor Name | text | |
| 2 | Location | location (GPS) | |
| 3 | Park Location | dropdown | one option per site code in `site_registry.yml` |
| 4 | Tree ID | text | |
| 5 | Photo | photo | |
| 6 | Diameter at Breast Height | number | measured 4 ft 6 in above ground with a diameter tape (see `method.qmd`) |
| 7 | Tree Height (ft) | number | |
| 8 | Tree Spread (tip to tip), direction 1 | number | |
| 9 | Tree Spread (tip to tip), direction 2 | number | |
| 10 | Tree Condition | dropdown (Good / Fair / Poor) | |
| 11 | Notes (e.g. mushroom) | text | |
| 12 | Type of Significant Tree | dropdown (Large mature tree / Young tree / Newly planted tree) | **new** — replaces inferring this from free-text Notes |
| 13 | Multi-branch? | dropdown (Yes / No) | **new** — replaces inferring this from free-text Notes |
| 14 | Estimated? | dropdown (Yes / No) | **new** — flags whether any measurement on this entry was estimated rather than directly taken |
| — | Species | text | added field; common or scientific name, if identifiable. Add this as the LAST question in the form, after Estimated? — inserting it earlier would shift every numbered field after it if EpicCollect5 auto-numbers sequentially. |

## Why this file exists

The original 2025 Newark inventory classified "Type of Significant Tree"
and "Multi-branch?" by keyword-matching the free-text Notes field (e.g.
looking for the word "cage" or "diverge"). This was fragile — a surveyor
phrasing a note differently would silently misclassify the tree — and gave
no way to represent species or flag an estimated measurement. Freezing the
form with explicit fields removes the guesswork for every future instance.
