# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.904 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.945 ± 0.017 | 0.923 ± 0.031 |
| small ResNet + ECA, mean pool | Cab Franc | 0.896 ± 0.023 | 0.888 ± 0.036 |
| small ResNet + ECA, mean pool | Chardonnay | 0.960 ± 0.005 | 0.919 ± 0.027 |
| small ResNet + ECA, mean pool | Vidal | 0.816 ± 0.048 | 0.887 ± 0.029 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 234.4 | 0.2 | 6.2 | 7.2 |
| small ResNet + ECA, mean pool | Cab Franc | 5.6 | 224.0 | 6.8 | 13.6 |
| small ResNet + ECA, mean pool | Chardonnay | 5.0 | 0.0 | 240.0 | 5.0 |
| small ResNet + ECA, mean pool | Vidal | 9.2 | 28.4 | 8.4 | 204.0 |
