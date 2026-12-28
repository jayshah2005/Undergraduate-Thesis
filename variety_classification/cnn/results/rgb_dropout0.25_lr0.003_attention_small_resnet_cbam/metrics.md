# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.891 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.894 ± 0.040 | 0.912 ± 0.027 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.868 ± 0.020 | 0.910 ± 0.032 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.962 ± 0.011 | 0.897 ± 0.027 |
| small ResNet + CBAM, attention pool | Vidal | 0.838 ± 0.069 | 0.846 ± 0.028 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 221.8 | 0.8 | 10.4 | 15.0 |
| small ResNet + CBAM, attention pool | Cab Franc | 5.4 | 217.0 | 9.6 | 18.0 |
| small ResNet + CBAM, attention pool | Chardonnay | 4.0 | 0.2 | 240.6 | 5.2 |
| small ResNet + CBAM, attention pool | Vidal | 12.2 | 20.6 | 7.8 | 209.4 |
