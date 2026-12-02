# Variety CNN: small ResNet, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, mean pool | 0.911 [0.900, 0.921] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.980 | 0.992 |
| small ResNet, mean pool | Cab Franc | 0.868 | 0.825 |
| small ResNet, mean pool | Chardonnay | 0.992 | 0.984 |
| small ResNet, mean pool | Vidal | 0.804 | 0.845 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 243 | 0 | 2 | 3 |
| small ResNet, mean pool | Cab Franc | 0 | 217 | 1 | 32 |
| small ResNet, mean pool | Chardonnay | 0 | 0 | 248 | 2 |
| small ResNet, mean pool | Vidal | 2 | 46 | 1 | 201 |
