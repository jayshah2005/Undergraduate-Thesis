# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.893 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.952 ± 0.049 | 0.973 ± 0.033 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.835 ± 0.081 | 0.857 ± 0.084 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.958 ± 0.026 | 0.961 ± 0.033 |
| small ResNet + CBAM, mean pool | Vidal | 0.829 ± 0.083 | 0.809 ± 0.075 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 236.0 | 0.0 | 4.4 | 7.6 |
| small ResNet + CBAM, mean pool | Cab Franc | 1.0 | 208.8 | 1.8 | 38.4 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.6 | 4.0 | 239.4 | 6.0 |
| small ResNet + CBAM, mean pool | Vidal | 5.2 | 33.8 | 3.8 | 207.2 |
