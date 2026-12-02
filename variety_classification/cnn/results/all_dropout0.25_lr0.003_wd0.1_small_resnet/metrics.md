# Variety CNN: small ResNet, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, mean pool | 0.908 [0.896, 0.919] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.996 | 1.000 |
| small ResNet, mean pool | Cab Franc | 0.848 | 0.815 |
| small ResNet, mean pool | Chardonnay | 0.988 | 0.984 |
| small ResNet, mean pool | Vidal | 0.800 | 0.833 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 247 | 0 | 0 | 1 |
| small ResNet, mean pool | Cab Franc | 0 | 212 | 2 | 36 |
| small ResNet, mean pool | Chardonnay | 0 | 0 | 247 | 3 |
| small ResNet, mean pool | Vidal | 0 | 48 | 2 | 200 |
