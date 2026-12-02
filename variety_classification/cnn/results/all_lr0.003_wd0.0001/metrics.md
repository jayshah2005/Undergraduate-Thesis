# Variety CNN: CNN, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, mean pool | 0.921 [0.911, 0.931] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, mean pool | Baco | 0.976 | 0.996 |
| CNN, mean pool | Cab Franc | 0.940 | 0.810 |
| CNN, mean pool | Chardonnay | 0.972 | 0.976 |
| CNN, mean pool | Vidal | 0.796 | 0.921 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 242 | 0 | 4 | 2 |
| CNN, mean pool | Cab Franc | 0 | 235 | 2 | 13 |
| CNN, mean pool | Chardonnay | 0 | 5 | 243 | 2 |
| CNN, mean pool | Vidal | 1 | 50 | 0 | 199 |
