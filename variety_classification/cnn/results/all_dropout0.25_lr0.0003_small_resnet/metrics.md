# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.881 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.935 ± 0.057 | 0.960 ± 0.063 |
| small ResNet, mean pool | Cab Franc | 0.839 ± 0.049 | 0.841 ± 0.070 |
| small ResNet, mean pool | Chardonnay | 0.955 ± 0.047 | 0.958 ± 0.017 |
| small ResNet, mean pool | Vidal | 0.794 ± 0.021 | 0.783 ± 0.062 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 231.8 | 0.4 | 3.4 | 12.4 |
| small ResNet, mean pool | Cab Franc | 0.6 | 209.8 | 4.6 | 35.0 |
| small ResNet, mean pool | Chardonnay | 0.4 | 1.8 | 238.8 | 9.0 |
| small ResNet, mean pool | Vidal | 9.8 | 39.0 | 2.6 | 198.6 |
