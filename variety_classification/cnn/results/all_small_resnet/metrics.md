# Variety CNN: small ResNet, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, mean pool | 0.909 [0.898, 0.919] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.980 | 1.000 |
| small ResNet, mean pool | Cab Franc | 0.872 | 0.820 |
| small ResNet, mean pool | Chardonnay | 0.988 | 0.980 |
| small ResNet, mean pool | Vidal | 0.796 | 0.840 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 243 | 0 | 2 | 3 |
| small ResNet, mean pool | Cab Franc | 0 | 218 | 0 | 32 |
| small ResNet, mean pool | Chardonnay | 0 | 0 | 247 | 3 |
| small ResNet, mean pool | Vidal | 0 | 48 | 3 | 199 |
