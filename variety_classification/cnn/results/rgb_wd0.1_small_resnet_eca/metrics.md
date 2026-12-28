# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.904 ± 0.011 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.939 ± 0.031 | 0.912 ± 0.018 |
| small ResNet + ECA, mean pool | Cab Franc | 0.890 ± 0.009 | 0.897 ± 0.035 |
| small ResNet + ECA, mean pool | Chardonnay | 0.964 ± 0.010 | 0.909 ± 0.027 |
| small ResNet + ECA, mean pool | Vidal | 0.822 ± 0.029 | 0.897 ± 0.027 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 232.8 | 0.0 | 9.6 | 5.6 |
| small ResNet + ECA, mean pool | Cab Franc | 7.8 | 222.4 | 6.6 | 13.2 |
| small ResNet + ECA, mean pool | Chardonnay | 4.0 | 0.0 | 241.0 | 5.0 |
| small ResNet + ECA, mean pool | Vidal | 10.6 | 25.8 | 8.0 | 205.6 |
