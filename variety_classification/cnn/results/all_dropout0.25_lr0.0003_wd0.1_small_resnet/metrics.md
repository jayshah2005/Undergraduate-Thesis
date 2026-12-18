# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.876 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.945 ± 0.034 | 0.959 ± 0.062 |
| small ResNet, mean pool | Cab Franc | 0.839 ± 0.036 | 0.845 ± 0.072 |
| small ResNet, mean pool | Chardonnay | 0.936 ± 0.036 | 0.952 ± 0.023 |
| small ResNet, mean pool | Vidal | 0.785 ± 0.049 | 0.770 ± 0.050 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 234.4 | 0.0 | 4.2 | 9.4 |
| small ResNet, mean pool | Cab Franc | 0.4 | 209.8 | 1.6 | 38.2 |
| small ResNet, mean pool | Chardonnay | 0.2 | 3.2 | 234.0 | 12.6 |
| small ResNet, mean pool | Vidal | 10.4 | 37.2 | 6.2 | 196.2 |
