# Variety classification

Predicting a leaf's variety (Baco / Cab Franc / Chardonnay / Vidal), and how much of the score needs more than a colour photograph. Results: each model folder's `results/<run>/final_report.md` (built by `report_runs.py` at the repo root for the CNN; it also lists logistic regression), and the best per task on [RESULTS.md](../RESULTS.md).

**Results and configurations:** [RESULTS.md](RESULTS.md) gives, per task, every method of this folder at its one fixed setting (set 1; each method tuned per fold is on [../RESULTS_TUNED.md](../RESULTS_TUNED.md)); [CONFIGURATIONS.md](CONFIGURATIONS.md) lists every model and setting trained. Both are rebuilt by `report_runs.py` at the repo root.

| path | what it is |
|---|---|
| [`logistic_regression/`](logistic_regression/) | logistic regression on the leaf's mean spectrum |
| [`cnn/`](cnn/) | small whole-leaf CNN |

Both use the same split (fold k tests on row Rk of every variety (each variety has its own rows R1–R5), the next row validates, and the other 3 train), and both take RGB as a setting: `--bands all` uses all 204 bands, `--bands rgb` only the bands nearest 640 / 550 / 460 nm.
