# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.907 [0.895, 0.918] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.984 | 1.000 |
| small ResNet + ECA, mean pool | Cab Franc | 0.860 | 0.827 |
| small ResNet + ECA, mean pool | Chardonnay | 0.964 | 0.996 |
| small ResNet + ECA, mean pool | Vidal | 0.820 | 0.813 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 244 | 0 | 0 | 4 |
| small ResNet + ECA, mean pool | Cab Franc | 0 | 215 | 1 | 34 |
| small ResNet + ECA, mean pool | Chardonnay | 0 | 0 | 241 | 9 |
| small ResNet + ECA, mean pool | Vidal | 0 | 45 | 0 | 205 |
