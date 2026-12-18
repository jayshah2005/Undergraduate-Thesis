# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.867 ± 0.026 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.947 ± 0.049 | 0.959 ± 0.055 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.800 ± 0.021 | 0.807 ± 0.027 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.938 ± 0.066 | 0.959 ± 0.029 |
| small ResNet + CBAM, mean pool | Vidal | 0.784 ± 0.046 | 0.756 ± 0.040 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 234.8 | 0.0 | 5.2 | 8.0 |
| small ResNet + CBAM, mean pool | Cab Franc | 2.2 | 200.0 | 4.2 | 43.6 |
| small ResNet + CBAM, mean pool | Chardonnay | 1.8 | 1.8 | 234.6 | 11.8 |
| small ResNet + CBAM, mean pool | Vidal | 6.8 | 46.2 | 1.0 | 196.0 |
