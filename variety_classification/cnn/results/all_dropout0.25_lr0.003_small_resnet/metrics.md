# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.856 ± 0.043 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.875 ± 0.076 | 0.911 ± 0.095 |
| small ResNet, mean pool | Cab Franc | 0.783 ± 0.029 | 0.892 ± 0.121 |
| small ResNet, mean pool | Chardonnay | 0.939 ± 0.072 | 0.935 ± 0.052 |
| small ResNet, mean pool | Vidal | 0.828 ± 0.084 | 0.741 ± 0.083 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 217.0 | 5.4 | 7.8 | 17.8 |
| small ResNet, mean pool | Cab Franc | 5.8 | 195.8 | 4.8 | 43.6 |
| small ResNet, mean pool | Chardonnay | 0.4 | 1.4 | 234.8 | 13.4 |
| small ResNet, mean pool | Vidal | 18.0 | 20.8 | 4.2 | 207.0 |
