# Variety CNN: small ResNet, attention pool, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, attention pool | 0.904 [0.887, 0.920] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.931 | 0.943 |
| small ResNet, attention pool | Cab Franc | 0.888 | 0.877 |
| small ResNet, attention pool | Chardonnay | 0.972 | 0.910 |
| small ResNet, attention pool | Vidal | 0.824 | 0.884 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 231 | 0 | 12 | 5 |
| small ResNet, attention pool | Cab Franc | 5 | 222 | 5 | 18 |
| small ResNet, attention pool | Chardonnay | 3 | 0 | 243 | 4 |
| small ResNet, attention pool | Vidal | 6 | 31 | 7 | 206 |
