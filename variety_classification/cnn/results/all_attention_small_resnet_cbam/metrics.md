# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, attention pool | 0.899 [0.889, 0.909] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.968 | 0.996 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.832 | 0.816 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.992 | 0.980 |
| small ResNet + CBAM, attention pool | Vidal | 0.804 | 0.807 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 240 | 0 | 0 | 8 |
| small ResNet + CBAM, attention pool | Cab Franc | 0 | 208 | 4 | 38 |
| small ResNet + CBAM, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| small ResNet + CBAM, attention pool | Vidal | 1 | 47 | 1 | 201 |
