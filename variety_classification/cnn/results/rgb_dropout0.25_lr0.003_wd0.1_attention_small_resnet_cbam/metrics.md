# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.878 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.845 ± 0.063 | 0.910 ± 0.023 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.850 ± 0.026 | 0.897 ± 0.012 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.959 ± 0.011 | 0.879 ± 0.022 |
| small ResNet + CBAM, attention pool | Vidal | 0.856 ± 0.019 | 0.830 ± 0.025 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 209.6 | 2.0 | 17.4 | 19.0 |
| small ResNet + CBAM, attention pool | Cab Franc | 9.4 | 212.6 | 8.4 | 19.6 |
| small ResNet + CBAM, attention pool | Chardonnay | 3.6 | 1.2 | 239.8 | 5.4 |
| small ResNet + CBAM, attention pool | Vidal | 7.6 | 21.2 | 7.2 | 214.0 |
