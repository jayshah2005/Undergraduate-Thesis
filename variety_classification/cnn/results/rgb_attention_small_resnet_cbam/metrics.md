# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

Same models, leaves and resamples as `final_report.md`. Sensitivity (= recall): share of positive leaves called positive. Specificity: share of negative leaves called negative. Precision: share of positive calls that are right. F1: harmonic mean of precision and sensitivity. A leaf is called positive at P ≥ 0.5.

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, attention pool | 0.911 [0.895, 0.927] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.935 | 0.963 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.884 | 0.917 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.980 | 0.894 |
| small ResNet + CBAM, attention pool | Vidal | 0.844 | 0.872 |

Confusion counts (rows = true variety, columns = predicted):

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 232 | 0 | 6 | 10 |
| small ResNet + CBAM, attention pool | Cab Franc | 3 | 221 | 9 | 17 |
| small ResNet + CBAM, attention pool | Chardonnay | 1 | 0 | 245 | 4 |
| small ResNet + CBAM, attention pool | Vidal | 5 | 20 | 14 | 211 |
