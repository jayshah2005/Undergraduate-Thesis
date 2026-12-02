# Variety CNN: CNN, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, mean pool | 0.906 [0.895, 0.916] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, mean pool | Baco | 0.992 | 0.898 |
| CNN, mean pool | Cab Franc | 0.856 | 0.870 |
| CNN, mean pool | Chardonnay | 0.980 | 0.996 |
| CNN, mean pool | Vidal | 0.796 | 0.858 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 246 | 0 | 0 | 2 |
| CNN, mean pool | Cab Franc | 9 | 214 | 1 | 26 |
| CNN, mean pool | Chardonnay | 0 | 0 | 245 | 5 |
| CNN, mean pool | Vidal | 19 | 32 | 0 | 199 |
