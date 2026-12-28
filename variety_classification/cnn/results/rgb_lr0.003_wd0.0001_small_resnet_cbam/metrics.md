# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.887 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.919 ± 0.027 | 0.913 ± 0.013 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.843 ± 0.030 | 0.882 ± 0.039 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.962 ± 0.011 | 0.898 ± 0.040 |
| small ResNet + CBAM, mean pool | Vidal | 0.822 ± 0.042 | 0.855 ± 0.042 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 227.8 | 1.6 | 7.8 | 10.8 |
| small ResNet + CBAM, mean pool | Cab Franc | 11.2 | 210.8 | 10.2 | 17.8 |
| small ResNet + CBAM, mean pool | Chardonnay | 2.8 | 0.0 | 240.6 | 6.6 |
| small ResNet + CBAM, mean pool | Vidal | 7.6 | 27.2 | 9.6 | 205.6 |
