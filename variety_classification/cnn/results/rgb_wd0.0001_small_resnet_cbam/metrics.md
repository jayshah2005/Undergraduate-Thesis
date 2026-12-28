# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.882 ± 0.006 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.920 ± 0.015 | 0.928 ± 0.020 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.859 ± 0.034 | 0.857 ± 0.030 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.970 ± 0.007 | 0.896 ± 0.019 |
| small ResNet + CBAM, mean pool | Vidal | 0.779 ± 0.061 | 0.848 ± 0.020 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 228.2 | 3.2 | 6.6 | 10.0 |
| small ResNet + CBAM, mean pool | Cab Franc | 6.6 | 214.8 | 9.0 | 19.6 |
| small ResNet + CBAM, mean pool | Chardonnay | 1.2 | 0.6 | 242.6 | 5.6 |
| small ResNet + CBAM, mean pool | Vidal | 10.0 | 32.6 | 12.6 | 194.8 |
