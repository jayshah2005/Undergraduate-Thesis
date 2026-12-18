# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.899 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.978 ± 0.015 | 0.966 ± 0.056 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.870 ± 0.064 | 0.819 ± 0.068 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.949 ± 0.080 | 0.986 ± 0.013 |
| small ResNet + CBAM, attention pool | Vidal | 0.801 ± 0.028 | 0.853 ± 0.077 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 242.6 | 0.2 | 0.8 | 4.4 |
| small ResNet + CBAM, attention pool | Cab Franc | 2.4 | 217.6 | 1.6 | 28.4 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.2 | 8.8 | 237.2 | 3.8 |
| small ResNet + CBAM, attention pool | Vidal | 6.6 | 42.0 | 1.2 | 200.2 |
