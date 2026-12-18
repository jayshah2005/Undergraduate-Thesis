# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.894 ± 0.022 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.944 ± 0.026 | 0.961 ± 0.047 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.834 ± 0.052 | 0.862 ± 0.034 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.994 ± 0.005 | 0.923 ± 0.038 |
| small ResNet + CBAM, attention pool | Vidal | 0.802 ± 0.012 | 0.833 ± 0.070 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 234.2 | 0.2 | 5.8 | 7.8 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.0 | 208.6 | 8.6 | 32.8 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.0 | 0.6 | 248.6 | 0.8 |
| small ResNet + CBAM, attention pool | Vidal | 9.8 | 33.0 | 6.8 | 200.4 |
