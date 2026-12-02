# Variety CNN: CNN, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, mean pool | 0.906 [0.897, 0.916] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, mean pool | Baco | 0.996 | 0.961 |
| CNN, mean pool | Cab Franc | 0.844 | 0.847 |
| CNN, mean pool | Chardonnay | 0.976 | 0.992 |
| CNN, mean pool | Vidal | 0.808 | 0.821 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 247 | 0 | 0 | 1 |
| CNN, mean pool | Cab Franc | 0 | 211 | 2 | 37 |
| CNN, mean pool | Chardonnay | 0 | 0 | 244 | 6 |
| CNN, mean pool | Vidal | 10 | 38 | 0 | 202 |
