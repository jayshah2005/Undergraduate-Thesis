# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.881 ± 0.022 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.965 ± 0.029 | 0.947 ± 0.059 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.827 ± 0.068 | 0.847 ± 0.095 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.938 ± 0.063 | 0.944 ± 0.045 |
| small ResNet + CBAM, mean pool | Vidal | 0.794 ± 0.061 | 0.808 ± 0.079 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 239.2 | 0.2 | 7.0 | 1.6 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.4 | 206.8 | 3.6 | 39.2 |
| small ResNet + CBAM, mean pool | Chardonnay | 1.2 | 6.0 | 234.4 | 8.4 |
| small ResNet + CBAM, mean pool | Vidal | 12.4 | 35.2 | 3.8 | 198.6 |
