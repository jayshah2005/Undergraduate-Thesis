# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.889 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.962 ± 0.036 | 0.929 ± 0.065 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.858 ± 0.046 | 0.853 ± 0.080 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.969 ± 0.026 | 0.978 ± 0.014 |
| small ResNet + CBAM, attention pool | Vidal | 0.769 ± 0.041 | 0.809 ± 0.043 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 238.6 | 2.0 | 1.6 | 5.8 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.0 | 214.6 | 2.4 | 33.0 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.4 | 0.2 | 242.2 | 7.2 |
| small ResNet + CBAM, attention pool | Vidal | 18.8 | 37.4 | 1.6 | 192.2 |
