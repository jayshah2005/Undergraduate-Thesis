# Variety CNN: CNN + ECA, attention pool, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, attention pool | 0.916 [0.900, 0.931] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.935 | 0.932 |
| CNN + ECA, attention pool | Cab Franc | 0.908 | 0.923 |
| CNN + ECA, attention pool | Chardonnay | 0.964 | 0.916 |
| CNN + ECA, attention pool | Vidal | 0.856 | 0.892 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 232 | 0 | 5 | 11 |
| CNN + ECA, attention pool | Cab Franc | 2 | 227 | 11 | 10 |
| CNN + ECA, attention pool | Chardonnay | 4 | 0 | 241 | 5 |
| CNN + ECA, attention pool | Vidal | 11 | 19 | 6 | 214 |
