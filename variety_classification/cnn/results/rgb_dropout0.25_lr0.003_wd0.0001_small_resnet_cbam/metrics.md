# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.869 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.883 ± 0.022 | 0.909 ± 0.037 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.842 ± 0.041 | 0.858 ± 0.030 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.972 ± 0.010 | 0.872 ± 0.028 |
| small ResNet + CBAM, mean pool | Vidal | 0.780 ± 0.060 | 0.838 ± 0.029 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 219.0 | 3.2 | 10.6 | 15.2 |
| small ResNet + CBAM, mean pool | Cab Franc | 10.0 | 210.6 | 11.6 | 17.8 |
| small ResNet + CBAM, mean pool | Chardonnay | 2.4 | 0.2 | 243.0 | 4.4 |
| small ResNet + CBAM, mean pool | Vidal | 9.8 | 31.6 | 13.6 | 195.0 |
