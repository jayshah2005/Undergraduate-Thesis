# Variety CNN: small ResNet, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, mean pool | 0.900 [0.886, 0.913] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.960 | 0.964 |
| small ResNet, mean pool | Cab Franc | 0.804 | 0.914 |
| small ResNet, mean pool | Chardonnay | 0.968 | 0.964 |
| small ResNet, mean pool | Vidal | 0.868 | 0.775 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 238 | 0 | 2 | 8 |
| small ResNet, mean pool | Cab Franc | 0 | 201 | 2 | 47 |
| small ResNet, mean pool | Chardonnay | 0 | 0 | 242 | 8 |
| small ResNet, mean pool | Vidal | 9 | 19 | 5 | 217 |
