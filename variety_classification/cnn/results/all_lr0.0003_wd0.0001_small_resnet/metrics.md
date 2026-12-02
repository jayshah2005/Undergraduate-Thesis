# Variety CNN: small ResNet, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, mean pool | 0.905 [0.894, 0.915] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.988 | 0.965 |
| small ResNet, mean pool | Cab Franc | 0.852 | 0.839 |
| small ResNet, mean pool | Chardonnay | 0.980 | 0.992 |
| small ResNet, mean pool | Vidal | 0.800 | 0.823 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 245 | 0 | 1 | 2 |
| small ResNet, mean pool | Cab Franc | 0 | 213 | 1 | 36 |
| small ResNet, mean pool | Chardonnay | 0 | 0 | 245 | 5 |
| small ResNet, mean pool | Vidal | 9 | 41 | 0 | 200 |
