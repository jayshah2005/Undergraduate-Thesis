# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.879 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.903 ± 0.032 | 0.912 ± 0.049 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.847 ± 0.033 | 0.874 ± 0.005 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.967 ± 0.005 | 0.880 ± 0.029 |
| small ResNet + CBAM, mean pool | Vidal | 0.800 ± 0.046 | 0.853 ± 0.012 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 224.0 | 1.6 | 10.0 | 12.4 |
| small ResNet + CBAM, mean pool | Cab Franc | 10.4 | 211.8 | 10.6 | 17.2 |
| small ResNet + CBAM, mean pool | Chardonnay | 3.0 | 0.4 | 241.8 | 4.8 |
| small ResNet + CBAM, mean pool | Vidal | 8.8 | 28.6 | 12.6 | 200.0 |
