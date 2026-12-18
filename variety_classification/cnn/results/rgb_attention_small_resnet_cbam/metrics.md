# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.889 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.879 ± 0.022 | 0.934 ± 0.018 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.878 ± 0.015 | 0.913 ± 0.023 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.977 ± 0.003 | 0.854 ± 0.029 |
| small ResNet + CBAM, attention pool | Vidal | 0.822 ± 0.042 | 0.863 ± 0.028 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 218.0 | 1.0 | 18.2 | 10.8 |
| small ResNet + CBAM, attention pool | Cab Franc | 5.6 | 219.4 | 7.6 | 17.4 |
| small ResNet + CBAM, attention pool | Chardonnay | 1.2 | 0.2 | 244.2 | 4.4 |
| small ResNet + CBAM, attention pool | Vidal | 8.6 | 19.8 | 16.2 | 205.4 |
