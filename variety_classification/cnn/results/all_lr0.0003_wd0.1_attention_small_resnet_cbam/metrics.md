# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.885 ± 0.025 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.935 ± 0.051 | 0.928 ± 0.064 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.836 ± 0.047 | 0.881 ± 0.077 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.956 ± 0.019 | 0.974 ± 0.028 |
| small ResNet + CBAM, attention pool | Vidal | 0.812 ± 0.045 | 0.779 ± 0.068 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 231.8 | 0.4 | 3.6 | 12.2 |
| small ResNet + CBAM, attention pool | Cab Franc | 1.2 | 209.0 | 2.6 | 37.2 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.8 | 0.0 | 239.0 | 10.2 |
| small ResNet + CBAM, attention pool | Vidal | 16.4 | 30.2 | 0.4 | 203.0 |
