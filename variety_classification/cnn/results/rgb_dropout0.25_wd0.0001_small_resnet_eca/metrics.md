# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.908 ± 0.014 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.941 ± 0.049 | 0.937 ± 0.015 |
| small ResNet + ECA, mean pool | Cab Franc | 0.906 ± 0.005 | 0.887 ± 0.014 |
| small ResNet + ECA, mean pool | Chardonnay | 0.965 ± 0.009 | 0.912 ± 0.036 |
| small ResNet + ECA, mean pool | Vidal | 0.819 ± 0.032 | 0.895 ± 0.029 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 233.4 | 2.0 | 7.0 | 5.6 |
| small ResNet + ECA, mean pool | Cab Franc | 3.8 | 226.4 | 6.4 | 13.4 |
| small ResNet + ECA, mean pool | Chardonnay | 3.6 | 0.2 | 241.2 | 5.0 |
| small ResNet + ECA, mean pool | Vidal | 8.2 | 26.8 | 10.2 | 204.8 |
