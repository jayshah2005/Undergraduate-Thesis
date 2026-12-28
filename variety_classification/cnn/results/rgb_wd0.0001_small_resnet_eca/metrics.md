# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.904 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.949 ± 0.029 | 0.933 ± 0.025 |
| small ResNet + ECA, mean pool | Cab Franc | 0.893 ± 0.021 | 0.881 ± 0.027 |
| small ResNet + ECA, mean pool | Chardonnay | 0.963 ± 0.011 | 0.910 ± 0.032 |
| small ResNet + ECA, mean pool | Vidal | 0.813 ± 0.040 | 0.893 ± 0.009 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 235.4 | 0.4 | 7.8 | 4.4 |
| small ResNet + ECA, mean pool | Cab Franc | 4.8 | 223.2 | 8.0 | 14.0 |
| small ResNet + ECA, mean pool | Chardonnay | 3.4 | 0.0 | 240.8 | 5.8 |
| small ResNet + ECA, mean pool | Vidal | 8.6 | 30.0 | 8.2 | 203.2 |
