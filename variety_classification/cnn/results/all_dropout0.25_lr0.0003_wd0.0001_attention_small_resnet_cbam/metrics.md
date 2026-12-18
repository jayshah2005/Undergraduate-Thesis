# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.900 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.968 ± 0.009 | 0.948 ± 0.059 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.870 ± 0.055 | 0.851 ± 0.055 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.977 ± 0.035 | 0.979 ± 0.017 |
| small ResNet + CBAM, attention pool | Vidal | 0.788 ± 0.015 | 0.833 ± 0.068 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 240.0 | 1.0 | 2.0 | 5.0 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.8 | 217.4 | 1.2 | 30.6 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.2 | 0.6 | 244.2 | 5.0 |
| small ResNet + CBAM, attention pool | Vidal | 13.2 | 37.6 | 2.2 | 197.0 |
