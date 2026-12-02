# Variety CNN: small ResNet, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, mean pool | 0.911 [0.899, 0.923] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.964 | 0.996 |
| small ResNet, mean pool | Cab Franc | 0.880 | 0.830 |
| small ResNet, mean pool | Chardonnay | 0.980 | 0.968 |
| small ResNet, mean pool | Vidal | 0.820 | 0.854 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 239 | 0 | 6 | 3 |
| small ResNet, mean pool | Cab Franc | 0 | 220 | 1 | 29 |
| small ResNet, mean pool | Chardonnay | 0 | 2 | 245 | 3 |
| small ResNet, mean pool | Vidal | 1 | 43 | 1 | 205 |
