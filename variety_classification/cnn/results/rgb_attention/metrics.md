# Variety CNN: CNN, attention pool, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, attention pool | 0.903 [0.886, 0.919] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, attention pool | Baco | 0.927 | 0.943 |
| CNN, attention pool | Cab Franc | 0.896 | 0.885 |
| CNN, attention pool | Chardonnay | 0.960 | 0.920 |
| CNN, attention pool | Vidal | 0.828 | 0.863 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, attention pool | Baco | 230 | 0 | 9 | 9 |
| CNN, attention pool | Cab Franc | 1 | 224 | 8 | 17 |
| CNN, attention pool | Chardonnay | 3 | 0 | 240 | 7 |
| CNN, attention pool | Vidal | 10 | 29 | 4 | 207 |
