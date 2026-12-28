# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.891 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.864 ± 0.048 | 0.944 ± 0.011 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.888 ± 0.012 | 0.888 ± 0.020 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.982 ± 0.005 | 0.877 ± 0.026 |
| small ResNet + CBAM, attention pool | Vidal | 0.830 ± 0.039 | 0.860 ± 0.034 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 214.2 | 2.2 | 17.2 | 14.4 |
| small ResNet + CBAM, attention pool | Cab Franc | 4.4 | 222.0 | 8.0 | 15.6 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.6 | 0.2 | 245.4 | 3.8 |
| small ResNet + CBAM, attention pool | Vidal | 7.6 | 25.6 | 9.4 | 207.4 |
