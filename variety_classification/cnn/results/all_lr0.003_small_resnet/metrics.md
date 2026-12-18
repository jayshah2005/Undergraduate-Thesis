# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.874 ± 0.027 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.948 ± 0.020 | 0.907 ± 0.074 |
| small ResNet, mean pool | Cab Franc | 0.820 ± 0.054 | 0.869 ± 0.071 |
| small ResNet, mean pool | Chardonnay | 0.919 ± 0.042 | 0.976 ± 0.035 |
| small ResNet, mean pool | Vidal | 0.808 ± 0.047 | 0.767 ± 0.059 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 235.2 | 0.0 | 1.4 | 11.4 |
| small ResNet, mean pool | Cab Franc | 3.0 | 205.0 | 1.8 | 40.2 |
| small ResNet, mean pool | Chardonnay | 5.6 | 3.6 | 229.8 | 11.0 |
| small ResNet, mean pool | Vidal | 16.8 | 28.6 | 2.6 | 202.0 |
