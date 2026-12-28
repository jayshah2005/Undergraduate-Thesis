# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.900 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.937 ± 0.027 | 0.947 ± 0.028 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.855 ± 0.010 | 0.901 ± 0.040 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.981 ± 0.003 | 0.884 ± 0.024 |
| small ResNet + CBAM, mean pool | Vidal | 0.826 ± 0.030 | 0.869 ± 0.025 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 232.4 | 1.0 | 6.8 | 7.8 |
| small ResNet + CBAM, mean pool | Cab Franc | 6.2 | 213.8 | 10.4 | 19.6 |
| small ResNet + CBAM, mean pool | Chardonnay | 1.2 | 0.0 | 245.2 | 3.6 |
| small ResNet + CBAM, mean pool | Vidal | 5.6 | 22.8 | 15.2 | 206.4 |
