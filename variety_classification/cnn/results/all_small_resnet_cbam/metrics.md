# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.882 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.952 ± 0.062 | 0.961 ± 0.071 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.872 ± 0.079 | 0.805 ± 0.110 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.920 ± 0.070 | 0.985 ± 0.008 |
| small ResNet + CBAM, mean pool | Vidal | 0.786 ± 0.015 | 0.823 ± 0.081 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 236.0 | 6.4 | 1.2 | 4.4 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.6 | 218.0 | 1.6 | 29.8 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.8 | 9.0 | 230.0 | 10.2 |
| small ResNet + CBAM, mean pool | Vidal | 9.6 | 43.2 | 0.6 | 196.6 |
