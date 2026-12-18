# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.882 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.981 ± 0.011 | 0.933 ± 0.089 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.814 ± 0.043 | 0.853 ± 0.064 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.954 ± 0.034 | 0.956 ± 0.030 |
| small ResNet + CBAM, mean pool | Vidal | 0.778 ± 0.027 | 0.795 ± 0.083 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 243.2 | 0.0 | 1.0 | 3.8 |
| small ResNet + CBAM, mean pool | Cab Franc | 3.8 | 203.6 | 4.4 | 38.2 |
| small ResNet + CBAM, mean pool | Chardonnay | 1.6 | 0.0 | 238.4 | 10.0 |
| small ResNet + CBAM, mean pool | Vidal | 14.0 | 35.8 | 5.6 | 194.6 |
