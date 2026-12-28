# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.901 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.926 ± 0.033 | 0.935 ± 0.033 |
| small ResNet + ECA, mean pool | Cab Franc | 0.882 ± 0.019 | 0.881 ± 0.041 |
| small ResNet + ECA, mean pool | Chardonnay | 0.960 ± 0.016 | 0.917 ± 0.029 |
| small ResNet + ECA, mean pool | Vidal | 0.836 ± 0.059 | 0.873 ± 0.014 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 229.6 | 2.0 | 8.4 | 8.0 |
| small ResNet + ECA, mean pool | Cab Franc | 4.0 | 220.6 | 8.2 | 17.2 |
| small ResNet + ECA, mean pool | Chardonnay | 4.6 | 0.4 | 240.0 | 5.0 |
| small ResNet + ECA, mean pool | Vidal | 7.8 | 27.8 | 5.4 | 209.0 |
