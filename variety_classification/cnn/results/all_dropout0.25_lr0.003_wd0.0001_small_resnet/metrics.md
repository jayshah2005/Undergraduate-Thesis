# Variety CNN: small ResNet, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, mean pool | 0.903 [0.891, 0.915] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.976 | 0.945 |
| small ResNet, mean pool | Cab Franc | 0.852 | 0.866 |
| small ResNet, mean pool | Chardonnay | 0.976 | 0.980 |
| small ResNet, mean pool | Vidal | 0.808 | 0.818 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 242 | 0 | 3 | 3 |
| small ResNet, mean pool | Cab Franc | 0 | 213 | 1 | 36 |
| small ResNet, mean pool | Chardonnay | 0 | 0 | 244 | 6 |
| small ResNet, mean pool | Vidal | 14 | 33 | 1 | 202 |
