# Variety CNN: small ResNet, attention pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.895 [0.885, 0.905] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.980 | 0.871 |
| small ResNet, attention pool | Cab Franc | 0.808 | 0.948 |
| small ResNet, attention pool | Chardonnay | 0.992 | 0.969 |
| small ResNet, attention pool | Vidal | 0.800 | 0.800 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 243 | 0 | 2 | 3 |
| small ResNet, attention pool | Cab Franc | 0 | 202 | 3 | 45 |
| small ResNet, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| small ResNet, attention pool | Vidal | 36 | 11 | 3 | 200 |
