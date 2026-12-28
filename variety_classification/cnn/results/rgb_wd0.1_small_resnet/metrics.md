# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.893 ± 0.022 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.910 ± 0.056 | 0.907 ± 0.057 |
| small ResNet, mean pool | Cab Franc | 0.890 ± 0.021 | 0.894 ± 0.029 |
| small ResNet, mean pool | Chardonnay | 0.950 ± 0.018 | 0.921 ± 0.012 |
| small ResNet, mean pool | Vidal | 0.823 ± 0.034 | 0.853 ± 0.051 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 225.8 | 0.6 | 6.6 | 15.0 |
| small ResNet, mean pool | Cab Franc | 6.0 | 222.4 | 6.4 | 15.2 |
| small ResNet, mean pool | Chardonnay | 6.8 | 0.0 | 237.4 | 5.8 |
| small ResNet, mean pool | Vidal | 10.8 | 26.0 | 7.4 | 205.8 |
