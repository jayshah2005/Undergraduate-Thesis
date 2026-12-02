# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.912 [0.902, 0.922] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.996 | 1.000 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.872 | 0.813 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.980 | 0.992 |
| small ResNet + CBAM, mean pool | Vidal | 0.800 | 0.847 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 247 | 0 | 0 | 1 |
| small ResNet + CBAM, mean pool | Cab Franc | 0 | 218 | 2 | 30 |
| small ResNet + CBAM, mean pool | Chardonnay | 0 | 0 | 245 | 5 |
| small ResNet + CBAM, mean pool | Vidal | 0 | 50 | 0 | 200 |
