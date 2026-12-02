# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.911 [0.894, 0.928] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.927 | 0.954 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.880 | 0.902 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.980 | 0.907 |
| small ResNet + CBAM, mean pool | Vidal | 0.856 | 0.881 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 230 | 0 | 8 | 10 |
| small ResNet + CBAM, mean pool | Cab Franc | 6 | 220 | 9 | 15 |
| small ResNet + CBAM, mean pool | Chardonnay | 1 | 0 | 245 | 4 |
| small ResNet + CBAM, mean pool | Vidal | 4 | 24 | 8 | 214 |
