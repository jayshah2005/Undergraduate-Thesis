# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.908 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.946 ± 0.012 | 0.957 ± 0.020 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.876 ± 0.034 | 0.899 ± 0.032 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.971 ± 0.005 | 0.911 ± 0.025 |
| small ResNet + CBAM, attention pool | Vidal | 0.838 ± 0.063 | 0.865 ± 0.018 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 234.6 | 1.2 | 4.8 | 7.4 |
| small ResNet + CBAM, attention pool | Cab Franc | 3.6 | 219.0 | 7.0 | 20.4 |
| small ResNet + CBAM, attention pool | Chardonnay | 1.8 | 0.4 | 242.8 | 5.0 |
| small ResNet + CBAM, attention pool | Vidal | 5.2 | 23.2 | 12.2 | 209.4 |
