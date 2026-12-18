# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.897 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.968 ± 0.015 | 0.971 ± 0.036 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.850 ± 0.037 | 0.846 ± 0.042 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.955 ± 0.049 | 0.972 ± 0.024 |
| small ResNet + CBAM, attention pool | Vidal | 0.815 ± 0.047 | 0.809 ± 0.045 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 240.0 | 0.0 | 3.4 | 4.6 |
| small ResNet + CBAM, attention pool | Cab Franc | 1.2 | 212.6 | 1.0 | 35.2 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.2 | 1.8 | 238.8 | 9.2 |
| small ResNet + CBAM, attention pool | Vidal | 6.0 | 37.6 | 2.6 | 203.8 |
