# Variety CNN: CNN + ECA, mean pool, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + ECA, mean pool | 0.916 [0.903, 0.930] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.956 | 0.971 |
| CNN + ECA, mean pool | Cab Franc | 0.932 | 0.866 |
| CNN + ECA, mean pool | Chardonnay | 0.980 | 0.932 |
| CNN + ECA, mean pool | Vidal | 0.796 | 0.896 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 237 | 0 | 2 | 9 |
| CNN + ECA, mean pool | Cab Franc | 2 | 233 | 5 | 10 |
| CNN + ECA, mean pool | Chardonnay | 1 | 0 | 245 | 4 |
| CNN + ECA, mean pool | Vidal | 4 | 36 | 11 | 199 |
