# Variety CNN: small ResNet, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, mean pool | 0.910 [0.898, 0.922] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.988 | 1.000 |
| small ResNet, mean pool | Cab Franc | 0.828 | 0.838 |
| small ResNet, mean pool | Chardonnay | 0.992 | 0.976 |
| small ResNet, mean pool | Vidal | 0.832 | 0.825 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 245 | 0 | 2 | 1 |
| small ResNet, mean pool | Cab Franc | 0 | 207 | 2 | 41 |
| small ResNet, mean pool | Chardonnay | 0 | 0 | 248 | 2 |
| small ResNet, mean pool | Vidal | 0 | 40 | 2 | 208 |
