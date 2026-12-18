# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.889 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.965 ± 0.018 | 0.965 ± 0.055 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.883 ± 0.068 | 0.806 ± 0.076 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.919 ± 0.079 | 0.961 ± 0.037 |
| small ResNet + CBAM, mean pool | Vidal | 0.790 ± 0.058 | 0.857 ± 0.066 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 239.4 | 0.0 | 5.0 | 3.6 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.4 | 220.8 | 3.2 | 25.6 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.6 | 14.2 | 229.8 | 5.4 |
| small ResNet + CBAM, mean pool | Vidal | 8.2 | 42.6 | 1.8 | 197.4 |
