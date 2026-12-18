# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.879 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.965 ± 0.030 | 0.931 ± 0.053 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.827 ± 0.038 | 0.844 ± 0.046 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.945 ± 0.040 | 0.977 ± 0.014 |
| small ResNet + CBAM, mean pool | Vidal | 0.782 ± 0.014 | 0.776 ± 0.062 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 239.2 | 0.2 | 1.0 | 7.6 |
| small ResNet + CBAM, mean pool | Cab Franc | 2.6 | 206.8 | 3.4 | 37.2 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.8 | 0.2 | 236.2 | 12.8 |
| small ResNet + CBAM, mean pool | Vidal | 14.8 | 38.4 | 1.4 | 195.4 |
