# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.883 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.944 ± 0.032 | 0.936 ± 0.067 |
| small ResNet, mean pool | Cab Franc | 0.839 ± 0.021 | 0.849 ± 0.043 |
| small ResNet, mean pool | Chardonnay | 0.965 ± 0.021 | 0.959 ± 0.015 |
| small ResNet, mean pool | Vidal | 0.786 ± 0.019 | 0.794 ± 0.039 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 234.2 | 0.0 | 5.2 | 8.6 |
| small ResNet, mean pool | Cab Franc | 2.2 | 209.8 | 3.8 | 34.2 |
| small ResNet, mean pool | Chardonnay | 0.2 | 0.0 | 241.2 | 8.6 |
| small ResNet, mean pool | Vidal | 14.4 | 37.8 | 1.4 | 196.4 |
