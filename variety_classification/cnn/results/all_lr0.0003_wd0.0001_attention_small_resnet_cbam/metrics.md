# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.888 ± 0.014 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.952 ± 0.034 | 0.930 ± 0.060 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.842 ± 0.038 | 0.875 ± 0.071 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.958 ± 0.021 | 0.978 ± 0.019 |
| small ResNet + CBAM, attention pool | Vidal | 0.800 ± 0.016 | 0.784 ± 0.042 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 236.0 | 0.0 | 3.2 | 8.8 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.0 | 210.6 | 2.2 | 37.2 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.2 | 0.4 | 239.6 | 9.8 |
| small ResNet + CBAM, attention pool | Vidal | 18.2 | 31.6 | 0.2 | 200.0 |
