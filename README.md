# Rittenhouse Park & Redd Trail Significant Tree Inventory (2026)

Report instance for the City of Newark Parks & Recreation 2026 significant
tree inventory of Rittenhouse Park and the Redd Trail network, generated
from the [TreeInventoryTemplate](https://github.com/aiwhoo/TreeInventoryTemplate).

Rendered report: `docs/` (open `docs/index.html`). Six pages — Motivation,
Method, Insights, Summary, **Observations**, Appendix. The
observations page (`observations.qmd`) is new in this instance and is not
part of the upstream template.

Source data: `data/roundUpData.csv` — EpicCollect5 export
`RHP_WRP2026_TreeInventory112226`, 388 entries collected July–November 2026
from the `npr-rittenhouse-and-redd-tree-inventory` project.

**This instance's form differs from the program's frozen form definition.**
It has no "Type of Significant Tree" question, no species data, and a
multi-select "Estimates" field in place of the Yes/No "Estimated?".
`data/processData.py`'s `COLUMN_RENAMES` is adapted accordingly, and the
"Reconciling the 2026 Form with the Standard Field Set" section of
`method.qmd` documents every difference and its effect on the figures.

Inclusion criteria for this survey: trees within 15 ft of the trail at
20 in. DBH or greater, plus any tree showing significant problems
regardless of size. Every entry is therefore a large mature tree by
definition. A blank "Multi-branch?" means No, per the survey team.

Still outstanding (manual steps the setup skill does not automate):

- No overview site map is published: the Google and Apple trail alignments
  for Redd Trail disagree with each other and with the ground. `index.qmd`'s
  Figure 1 map embed was removed and the remaining figures renumbered 1-12.
- Replace `assets/EpicCollect5.png`, which is still Newark's 2025 form
  screenshot, with this project's own.

## Starting a new instance

This repo is a template. The Newark inventory above is the worked example
it ships with. To produce a report for a new site:

Prerequisite: `pip install -r requirements.txt` (installs pandas, numpy,
plotly, PyYAML, pytest, and Jupyter — Quarto's Python engine needs Jupyter
to execute any `.qmd` code chunk).

1. Clone a new EpicCollect5 project using the field list in
   [`epicollect5/form-definition.md`](epicollect5/form-definition.md).
2. Edit [`site_registry.yml`](site_registry.yml) with the new project's
   corridor/park names and site codes.
3. Edit [`_variables.yml`](_variables.yml) with the new map embed URL.
4. Update the `title`/`subtitle`/`author`/`date` frontmatter in `index.qmd`
   and `_quarto.yml`'s `website.title`.
5. Export the EpicCollect5 data and save it as `data/roundUpData.csv`.
6. Ignore `data/roundUpData.py` — it is a Newark-specific staging script
   (downloads from a hardcoded Google Sheet), not part of this flow.
7. Run `cd data && python3 processData.py && cd ..` to regenerate
   `data/processedTreeData.csv` and `data/processing_stats.yml`.
8. Run `quarto render` and review the output in `docs/`.
9. Replace the Newark-specific assets: the three raw-data links in
   `appendix.qmd` (EpicCollect5 dashboard, Google Sheet export, and photo
   gallery URLs) and `assets/EpicCollect5.png` (a screenshot of Newark's
   EpicCollect5 form, displayed in `method.qmd`).
10. Rewrite the analyst-narrative sections marked
    `<!-- ANALYST: rewrite for new instance -->` in `summary.qmd` and
    `inventoryInsights.qmd` — these are qualitative judgments that don't
    come from the data and need a human pass each season.

This is currently a manual process; a future skill is planned to automate
steps 1–7.
