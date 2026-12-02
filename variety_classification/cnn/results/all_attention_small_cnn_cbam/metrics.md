# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, attention pool | 0.918 [0.907, 0.928] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.972 | 0.931 |
| CNN + CBAM, attention pool | Cab Franc | 0.912 | 0.870 |
| CNN + CBAM, attention pool | Chardonnay | 0.992 | 0.988 |
| CNN + CBAM, attention pool | Vidal | 0.796 | 0.881 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 241 | 0 | 3 | 4 |
| CNN + CBAM, attention pool | Cab Franc | 1 | 228 | 0 | 21 |
| CNN + CBAM, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| CNN + CBAM, attention pool | Vidal | 17 | 34 | 0 | 199 |
