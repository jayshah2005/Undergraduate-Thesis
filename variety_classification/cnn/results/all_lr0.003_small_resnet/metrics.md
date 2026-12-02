# Variety CNN: small ResNet, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, mean pool | 0.894 [0.882, 0.905] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.980 | 0.920 |
| small ResNet, mean pool | Cab Franc | 0.816 | 0.879 |
| small ResNet, mean pool | Chardonnay | 0.960 | 0.996 |
| small ResNet, mean pool | Vidal | 0.820 | 0.785 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 243 | 0 | 0 | 5 |
| small ResNet, mean pool | Cab Franc | 1 | 204 | 1 | 44 |
| small ResNet, mean pool | Chardonnay | 3 | 0 | 240 | 7 |
| small ResNet, mean pool | Vidal | 17 | 28 | 0 | 205 |
