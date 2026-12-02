# Variety CNN: CNN + CBAM, attention pool, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.937 [0.922, 0.951] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.940 | 0.971 |
| CNN + CBAM, attention pool | Cab Franc | 0.920 | 0.920 |
| CNN + CBAM, attention pool | Chardonnay | 0.980 | 0.976 |
| CNN + CBAM, attention pool | Vidal | 0.908 | 0.883 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 233 | 2 | 2 | 11 |
| CNN + CBAM, attention pool | Cab Franc | 2 | 230 | 3 | 15 |
| CNN + CBAM, attention pool | Chardonnay | 1 | 0 | 245 | 4 |
| CNN + CBAM, attention pool | Vidal | 4 | 18 | 1 | 227 |
