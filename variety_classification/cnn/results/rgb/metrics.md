# Variety CNN: CNN, mean pool, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, mean pool | 0.918 [0.903, 0.932] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, mean pool | Baco | 0.944 | 0.944 |
| CNN, mean pool | Cab Franc | 0.920 | 0.891 |
| CNN, mean pool | Chardonnay | 0.972 | 0.960 |
| CNN, mean pool | Vidal | 0.836 | 0.874 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 234 | 0 | 2 | 12 |
| CNN, mean pool | Cab Franc | 1 | 230 | 5 | 14 |
| CNN, mean pool | Chardonnay | 3 | 0 | 243 | 4 |
| CNN, mean pool | Vidal | 10 | 28 | 3 | 209 |
