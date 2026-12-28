# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.874 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.892 ± 0.019 | 0.924 ± 0.028 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.850 ± 0.023 | 0.859 ± 0.036 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.969 ± 0.009 | 0.862 ± 0.024 |
| small ResNet + CBAM, mean pool | Vidal | 0.787 ± 0.065 | 0.855 ± 0.019 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 221.2 | 0.8 | 13.2 | 12.8 |
| small ResNet + CBAM, mean pool | Cab Franc | 10.2 | 212.4 | 11.8 | 15.6 |
| small ResNet + CBAM, mean pool | Chardonnay | 2.0 | 1.0 | 242.2 | 4.8 |
| small ResNet + CBAM, mean pool | Vidal | 6.0 | 33.4 | 13.8 | 196.8 |
