# Variety CNN: small ResNet, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, mean pool | 0.910 [0.898, 0.923] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, mean pool | Baco | 1.000 | 0.996 |
| small ResNet, mean pool | Cab Franc | 0.844 | 0.868 |
| small ResNet, mean pool | Chardonnay | 0.932 | 0.991 |
| small ResNet, mean pool | Vidal | 0.864 | 0.797 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 248 | 0 | 0 | 0 |
| small ResNet, mean pool | Cab Franc | 0 | 211 | 1 | 38 |
| small ResNet, mean pool | Chardonnay | 0 | 0 | 233 | 17 |
| small ResNet, mean pool | Vidal | 1 | 32 | 1 | 216 |
