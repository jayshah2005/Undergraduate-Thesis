# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.907 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.935 ± 0.029 | 0.949 ± 0.014 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.883 ± 0.016 | 0.897 ± 0.032 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.969 ± 0.012 | 0.897 ± 0.021 |
| small ResNet + CBAM, attention pool | Vidal | 0.839 ± 0.048 | 0.885 ± 0.018 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 232.0 | 2.2 | 8.2 | 5.6 |
| small ResNet + CBAM, attention pool | Cab Franc | 6.2 | 220.8 | 6.8 | 16.2 |
| small ResNet + CBAM, attention pool | Chardonnay | 2.0 | 0.4 | 242.2 | 5.4 |
| small ResNet + CBAM, attention pool | Vidal | 4.2 | 23.0 | 13.0 | 209.8 |
