# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.896 [0.884, 0.908] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.964 | 0.923 |
| CNN + ECA, mean pool | Cab Franc | 0.828 | 0.881 |
| CNN + ECA, mean pool | Chardonnay | 0.988 | 0.980 |
| CNN + ECA, mean pool | Vidal | 0.804 | 0.798 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 239 | 0 | 0 | 9 |
| CNN + ECA, mean pool | Cab Franc | 0 | 207 | 4 | 39 |
| CNN + ECA, mean pool | Chardonnay | 0 | 0 | 247 | 3 |
| CNN + ECA, mean pool | Vidal | 20 | 28 | 1 | 201 |
