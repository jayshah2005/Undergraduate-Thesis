# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.887 ± 0.007 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.908 ± 0.047 | 0.901 ± 0.026 |
| small ResNet + ECA, mean pool | Cab Franc | 0.877 ± 0.031 | 0.881 ± 0.055 |
| small ResNet + ECA, mean pool | Chardonnay | 0.962 ± 0.010 | 0.904 ± 0.027 |
| small ResNet + ECA, mean pool | Vidal | 0.802 ± 0.083 | 0.869 ± 0.036 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 225.2 | 3.0 | 11.0 | 8.8 |
| small ResNet + ECA, mean pool | Cab Franc | 5.4 | 219.2 | 7.8 | 17.6 |
| small ResNet + ECA, mean pool | Chardonnay | 4.4 | 0.4 | 240.4 | 4.8 |
| small ResNet + ECA, mean pool | Vidal | 15.4 | 27.2 | 6.8 | 200.6 |
