# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.908 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.957 ± 0.030 | 0.931 ± 0.025 |
| small ResNet + ECA, mean pool | Cab Franc | 0.913 ± 0.012 | 0.891 ± 0.029 |
| small ResNet + ECA, mean pool | Chardonnay | 0.961 ± 0.012 | 0.918 ± 0.034 |
| small ResNet + ECA, mean pool | Vidal | 0.803 ± 0.027 | 0.893 ± 0.024 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 237.4 | 1.2 | 4.0 | 5.4 |
| small ResNet + ECA, mean pool | Cab Franc | 3.0 | 228.2 | 6.0 | 12.8 |
| small ResNet + ECA, mean pool | Chardonnay | 3.6 | 0.4 | 240.2 | 5.8 |
| small ResNet + ECA, mean pool | Vidal | 11.0 | 26.4 | 11.8 | 200.8 |
