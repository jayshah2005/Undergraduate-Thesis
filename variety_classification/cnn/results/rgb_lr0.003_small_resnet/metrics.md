# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.873 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.903 ± 0.045 | 0.874 ± 0.032 |
| small ResNet, mean pool | Cab Franc | 0.866 ± 0.030 | 0.889 ± 0.021 |
| small ResNet, mean pool | Chardonnay | 0.930 ± 0.012 | 0.875 ± 0.039 |
| small ResNet, mean pool | Vidal | 0.794 ± 0.020 | 0.858 ± 0.029 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 224.0 | 2.0 | 14.4 | 7.6 |
| small ResNet, mean pool | Cab Franc | 7.4 | 216.4 | 7.0 | 19.2 |
| small ResNet, mean pool | Chardonnay | 11.0 | 0.2 | 232.6 | 6.2 |
| small ResNet, mean pool | Vidal | 14.2 | 25.0 | 12.4 | 198.4 |
