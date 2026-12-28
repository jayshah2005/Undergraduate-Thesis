# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.903 ± 0.011 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.912 ± 0.036 | 0.949 ± 0.013 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.898 ± 0.021 | 0.881 ± 0.017 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.977 ± 0.012 | 0.903 ± 0.025 |
| small ResNet + CBAM, attention pool | Vidal | 0.827 ± 0.040 | 0.882 ± 0.016 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 226.2 | 1.4 | 12.0 | 8.4 |
| small ResNet + CBAM, attention pool | Cab Franc | 4.8 | 224.4 | 5.2 | 15.6 |
| small ResNet + CBAM, attention pool | Chardonnay | 2.2 | 0.0 | 244.2 | 3.6 |
| small ResNet + CBAM, attention pool | Vidal | 5.0 | 29.0 | 9.2 | 206.8 |
