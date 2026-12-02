# Variety CNN: CNN, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN, mean pool | 0.910 [0.899, 0.921] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN, mean pool | Baco | 0.931 | 0.924 |
| CNN, mean pool | Cab Franc | 0.920 | 0.885 |
| CNN, mean pool | Chardonnay | 0.992 | 0.922 |
| CNN, mean pool | Vidal | 0.796 | 0.909 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 231 | 0 | 12 | 5 |
| CNN, mean pool | Cab Franc | 0 | 230 | 7 | 13 |
| CNN, mean pool | Chardonnay | 0 | 0 | 248 | 2 |
| CNN, mean pool | Vidal | 19 | 30 | 2 | 199 |
