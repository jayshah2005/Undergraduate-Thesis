# Variety CNN: small ResNet, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, mean pool | 0.900 [0.888, 0.912] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.968 | 0.988 |
| small ResNet, mean pool | Cab Franc | 0.856 | 0.836 |
| small ResNet, mean pool | Chardonnay | 0.960 | 0.980 |
| small ResNet, mean pool | Vidal | 0.816 | 0.803 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 240 | 0 | 3 | 5 |
| small ResNet, mean pool | Cab Franc | 0 | 214 | 1 | 35 |
| small ResNet, mean pool | Chardonnay | 0 | 0 | 240 | 10 |
| small ResNet, mean pool | Vidal | 3 | 42 | 1 | 204 |
