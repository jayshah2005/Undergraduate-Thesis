# Variety CNN: CNN, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, mean pool | 0.913 [0.902, 0.923] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, mean pool | Baco | 0.976 | 1.000 |
| CNN, mean pool | Cab Franc | 0.892 | 0.808 |
| CNN, mean pool | Chardonnay | 0.996 | 0.980 |
| CNN, mean pool | Vidal | 0.788 | 0.872 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 242 | 0 | 5 | 1 |
| CNN, mean pool | Cab Franc | 0 | 223 | 0 | 27 |
| CNN, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| CNN, mean pool | Vidal | 0 | 53 | 0 | 197 |
