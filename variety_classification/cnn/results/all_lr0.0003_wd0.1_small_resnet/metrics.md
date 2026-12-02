# Variety CNN: small ResNet, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, mean pool | 0.899 [0.888, 0.910] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.960 | 0.971 |
| small ResNet, mean pool | Cab Franc | 0.848 | 0.838 |
| small ResNet, mean pool | Chardonnay | 0.980 | 0.976 |
| small ResNet, mean pool | Vidal | 0.808 | 0.811 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 238 | 0 | 4 | 6 |
| small ResNet, mean pool | Cab Franc | 0 | 212 | 2 | 36 |
| small ResNet, mean pool | Chardonnay | 0 | 0 | 245 | 5 |
| small ResNet, mean pool | Vidal | 7 | 41 | 0 | 202 |
