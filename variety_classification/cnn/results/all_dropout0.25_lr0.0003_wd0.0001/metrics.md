# Variety CNN: CNN, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, mean pool | 0.903 [0.890, 0.914] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, mean pool | Baco | 0.992 | 1.000 |
| CNN, mean pool | Cab Franc | 0.852 | 0.792 |
| CNN, mean pool | Chardonnay | 1.000 | 0.965 |
| CNN, mean pool | Vidal | 0.768 | 0.857 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 246 | 0 | 1 | 1 |
| CNN, mean pool | Cab Franc | 0 | 213 | 6 | 31 |
| CNN, mean pool | Chardonnay | 0 | 0 | 250 | 0 |
| CNN, mean pool | Vidal | 0 | 56 | 2 | 192 |
