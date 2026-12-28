# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.903 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.955 ± 0.035 | 0.934 ± 0.057 |
| small ResNet, mean pool | Cab Franc | 0.900 ± 0.022 | 0.883 ± 0.024 |
| small ResNet, mean pool | Chardonnay | 0.965 ± 0.017 | 0.907 ± 0.023 |
| small ResNet, mean pool | Vidal | 0.791 ± 0.033 | 0.888 ± 0.012 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 236.8 | 0.4 | 6.6 | 4.2 |
| small ResNet, mean pool | Cab Franc | 1.8 | 225.0 | 8.6 | 14.6 |
| small ResNet, mean pool | Chardonnay | 2.6 | 0.0 | 241.2 | 6.2 |
| small ResNet, mean pool | Vidal | 13.0 | 29.6 | 9.6 | 197.8 |
