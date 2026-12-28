# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.887 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.915 ± 0.023 | 0.930 ± 0.050 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.832 ± 0.026 | 0.893 ± 0.051 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.970 ± 0.008 | 0.884 ± 0.045 |
| small ResNet + CBAM, attention pool | Vidal | 0.830 ± 0.035 | 0.848 ± 0.015 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 227.0 | 2.6 | 8.4 | 10.0 |
| small ResNet + CBAM, attention pool | Cab Franc | 8.2 | 208.0 | 12.2 | 21.6 |
| small ResNet + CBAM, attention pool | Chardonnay | 1.0 | 0.8 | 242.4 | 5.8 |
| small ResNet + CBAM, attention pool | Vidal | 8.6 | 22.0 | 11.8 | 207.6 |
