# Variety CNN: small ResNet, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, mean pool | 0.898 [0.885, 0.910] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.996 | 0.954 |
| small ResNet, mean pool | Cab Franc | 0.880 | 0.853 |
| small ResNet, mean pool | Chardonnay | 0.932 | 0.971 |
| small ResNet, mean pool | Vidal | 0.784 | 0.813 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 247 | 0 | 1 | 0 |
| small ResNet, mean pool | Cab Franc | 1 | 220 | 1 | 28 |
| small ResNet, mean pool | Chardonnay | 0 | 0 | 233 | 17 |
| small ResNet, mean pool | Vidal | 11 | 38 | 5 | 196 |
