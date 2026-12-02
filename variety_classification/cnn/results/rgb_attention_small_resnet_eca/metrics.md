# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, attention pool | 0.911 [0.895, 0.926] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.935 | 0.955 |
| small ResNet + ECA, attention pool | Cab Franc | 0.904 | 0.879 |
| small ResNet + ECA, attention pool | Chardonnay | 0.976 | 0.928 |
| small ResNet + ECA, attention pool | Vidal | 0.828 | 0.881 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 232 | 0 | 10 | 6 |
| small ResNet + ECA, attention pool | Cab Franc | 2 | 226 | 4 | 18 |
| small ResNet + ECA, attention pool | Chardonnay | 2 | 0 | 244 | 4 |
| small ResNet + ECA, attention pool | Vidal | 7 | 31 | 5 | 207 |
