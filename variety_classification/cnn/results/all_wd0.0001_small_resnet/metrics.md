# Variety CNN: small ResNet, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, mean pool | 0.906 [0.895, 0.916] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.984 | 0.964 |
| small ResNet, mean pool | Cab Franc | 0.840 | 0.850 |
| small ResNet, mean pool | Chardonnay | 0.984 | 0.984 |
| small ResNet, mean pool | Vidal | 0.816 | 0.823 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 244 | 0 | 2 | 2 |
| small ResNet, mean pool | Cab Franc | 0 | 210 | 2 | 38 |
| small ResNet, mean pool | Chardonnay | 0 | 0 | 246 | 4 |
| small ResNet, mean pool | Vidal | 9 | 37 | 0 | 204 |
