# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.900 ± 0.014 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.939 ± 0.040 | 0.944 ± 0.005 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.879 ± 0.016 | 0.868 ± 0.026 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.969 ± 0.015 | 0.910 ± 0.047 |
| small ResNet + CBAM, mean pool | Vidal | 0.813 ± 0.044 | 0.881 ± 0.019 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 232.8 | 0.4 | 7.2 | 7.6 |
| small ResNet + CBAM, mean pool | Cab Franc | 7.6 | 219.8 | 7.0 | 15.6 |
| small ResNet + CBAM, mean pool | Chardonnay | 3.2 | 0.0 | 242.2 | 4.6 |
| small ResNet + CBAM, mean pool | Vidal | 3.0 | 33.4 | 10.4 | 203.2 |
