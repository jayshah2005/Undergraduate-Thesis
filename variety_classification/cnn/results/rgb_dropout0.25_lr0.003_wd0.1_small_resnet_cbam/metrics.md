# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.881 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.915 ± 0.038 | 0.932 ± 0.045 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.846 ± 0.041 | 0.871 ± 0.039 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.967 ± 0.013 | 0.886 ± 0.053 |
| small ResNet + CBAM, mean pool | Vidal | 0.798 ± 0.032 | 0.841 ± 0.021 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 227.0 | 1.0 | 11.6 | 8.4 |
| small ResNet + CBAM, mean pool | Cab Franc | 7.0 | 211.4 | 8.4 | 23.2 |
| small ResNet + CBAM, mean pool | Chardonnay | 1.8 | 0.4 | 241.8 | 6.0 |
| small ResNet + CBAM, mean pool | Vidal | 8.4 | 30.4 | 11.8 | 199.4 |
