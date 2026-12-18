# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.897 ± 0.011 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.964 ± 0.024 | 0.944 ± 0.058 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.838 ± 0.035 | 0.863 ± 0.045 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.963 ± 0.033 | 0.990 ± 0.010 |
| small ResNet + CBAM, attention pool | Vidal | 0.822 ± 0.042 | 0.801 ± 0.054 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 239.0 | 0.0 | 1.2 | 7.8 |
| small ResNet + CBAM, attention pool | Cab Franc | 3.0 | 209.6 | 1.2 | 36.2 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.6 | 0.4 | 240.8 | 8.2 |
| small ResNet + CBAM, attention pool | Vidal | 11.2 | 33.2 | 0.2 | 205.4 |
