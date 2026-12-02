# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.919 [0.905, 0.934] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.964 | 0.948 |
| small ResNet + ECA, mean pool | Cab Franc | 0.916 | 0.888 |
| small ResNet + ECA, mean pool | Chardonnay | 0.968 | 0.942 |
| small ResNet + ECA, mean pool | Vidal | 0.828 | 0.896 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 239 | 0 | 3 | 6 |
| small ResNet + ECA, mean pool | Cab Franc | 4 | 229 | 4 | 13 |
| small ResNet + ECA, mean pool | Chardonnay | 3 | 0 | 242 | 5 |
| small ResNet + ECA, mean pool | Vidal | 6 | 29 | 8 | 207 |
