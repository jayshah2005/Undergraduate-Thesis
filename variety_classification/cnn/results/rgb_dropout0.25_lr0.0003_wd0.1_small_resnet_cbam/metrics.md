# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.907 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.946 ± 0.018 | 0.953 ± 0.017 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.878 ± 0.030 | 0.892 ± 0.050 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.982 ± 0.004 | 0.898 ± 0.015 |
| small ResNet + CBAM, mean pool | Vidal | 0.823 ± 0.072 | 0.888 ± 0.017 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 234.6 | 1.2 | 5.6 | 6.6 |
| small ResNet + CBAM, mean pool | Cab Franc | 7.0 | 219.4 | 7.8 | 15.8 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.8 | 0.2 | 245.4 | 3.6 |
| small ResNet + CBAM, mean pool | Vidal | 3.8 | 26.0 | 14.4 | 205.8 |
