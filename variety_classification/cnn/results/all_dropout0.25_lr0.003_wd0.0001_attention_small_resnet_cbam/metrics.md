# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.879 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.956 ± 0.036 | 0.969 ± 0.042 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.826 ± 0.075 | 0.799 ± 0.067 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.951 ± 0.063 | 0.976 ± 0.034 |
| small ResNet + CBAM, attention pool | Vidal | 0.782 ± 0.017 | 0.794 ± 0.064 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 237.0 | 0.0 | 3.2 | 7.8 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.0 | 206.6 | 2.2 | 41.2 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.0 | 8.8 | 237.8 | 3.4 |
| small ResNet + CBAM, attention pool | Vidal | 8.0 | 45.8 | 0.8 | 195.4 |
