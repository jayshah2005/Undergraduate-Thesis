# Variety CNN: CNN, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, mean pool | 0.899 [0.888, 0.910] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, mean pool | Baco | 0.968 | 0.968 |
| CNN, mean pool | Cab Franc | 0.828 | 0.835 |
| CNN, mean pool | Chardonnay | 0.992 | 0.943 |
| CNN, mean pool | Vidal | 0.808 | 0.845 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 240 | 0 | 8 | 0 |
| CNN, mean pool | Cab Franc | 0 | 207 | 7 | 36 |
| CNN, mean pool | Chardonnay | 1 | 0 | 248 | 1 |
| CNN, mean pool | Vidal | 7 | 41 | 0 | 202 |
