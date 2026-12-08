# Disease classification

Detecting leafroll and red blotch on held-out field rows, one variety at a time or with varieties pooled.

**Results and configurations:** [RESULTS.md](RESULTS.md) lists the networks, bands, leaf sets and settings tried, a summary per task, set 1 (each method at one setting for all folds, the one with the lowest validation loss averaged over the folds, ranked on 204 bands and RGB), set 2 (the grid tuned per fold) and every model at every setting (all categories: [../RESULTS.md](../RESULTS.md), [../RESULTS_TUNED.md](../RESULTS_TUNED.md)); [CONFIGURATIONS.md](CONFIGURATIONS.md) lists every model and setting trained. Both are rebuilt by `report_runs.py` at the repo root.

| path | what it is |
|---|---|
| [`logistic_regression/`](logistic_regression/) | logistic regression on the leaf's mean spectrum (the baseline), plus the leaves, labels, row folds and scoring every model uses |
| [`within_variety_disease_cnn/`](within_variety_disease_cnn/) | one whole-leaf CNN per variety (Baco, Chardonnay, Vidal), trained on that variety only |
| [`cnn/`](cnn/) | one whole-leaf CNN for pooled varieties (all 998 leaves, or Baco + Chardonnay + Vidal); holds the network and training code both CNN folders use |
| [`REPORT.md`](REPORT.md) | short summary: CNN vs logistic regression, within-variety vs pooled, full spectrum vs RGB |

Every CNN sees a 212 × 212 canvas (the largest leaf, rounded up) with 204 bands or 3 RGB bands.
