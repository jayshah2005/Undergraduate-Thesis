# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.885 ± 0.029 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.964 ± 0.037 | 0.930 ± 0.126 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.818 ± 0.046 | 0.842 ± 0.063 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.961 ± 0.072 | 0.936 ± 0.044 |
| small ResNet + CBAM, mean pool | Vidal | 0.798 ± 0.007 | 0.846 ± 0.041 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 239.0 | 0.2 | 4.8 | 4.0 |
| small ResNet + CBAM, mean pool | Cab Franc | 3.0 | 204.6 | 11.6 | 30.8 |
| small ResNet + CBAM, mean pool | Chardonnay | 7.8 | 0.0 | 240.2 | 2.0 |
| small ResNet + CBAM, mean pool | Vidal | 11.2 | 39.0 | 0.4 | 199.4 |
