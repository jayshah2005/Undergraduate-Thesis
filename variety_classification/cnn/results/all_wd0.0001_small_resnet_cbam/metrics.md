# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.891 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.977 ± 0.026 | 0.936 ± 0.073 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.810 ± 0.041 | 0.865 ± 0.069 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.980 ± 0.009 | 0.967 ± 0.024 |
| small ResNet + CBAM, mean pool | Vidal | 0.797 ± 0.056 | 0.801 ± 0.028 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 242.2 | 0.8 | 1.4 | 3.6 |
| small ResNet + CBAM, mean pool | Cab Franc | 2.2 | 202.6 | 3.6 | 41.6 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.6 | 0.0 | 245.0 | 4.4 |
| small ResNet + CBAM, mean pool | Vidal | 15.2 | 32.0 | 3.6 | 199.2 |
