# Variety CNN: small ResNet, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, mean pool | 0.898 [0.886, 0.910] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.968 | 0.996 |
| small ResNet, mean pool | Cab Franc | 0.860 | 0.824 |
| small ResNet, mean pool | Chardonnay | 0.952 | 0.983 |
| small ResNet, mean pool | Vidal | 0.812 | 0.799 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 240 | 0 | 4 | 4 |
| small ResNet, mean pool | Cab Franc | 0 | 215 | 0 | 35 |
| small ResNet, mean pool | Chardonnay | 0 | 0 | 238 | 12 |
| small ResNet, mean pool | Vidal | 1 | 46 | 0 | 203 |
