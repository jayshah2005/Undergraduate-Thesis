# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.903 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.946 ± 0.043 | 0.942 ± 0.049 |
| small ResNet, mean pool | Cab Franc | 0.897 ± 0.014 | 0.881 ± 0.037 |
| small ResNet, mean pool | Chardonnay | 0.967 ± 0.011 | 0.900 ± 0.026 |
| small ResNet, mean pool | Vidal | 0.802 ± 0.047 | 0.890 ± 0.016 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 234.6 | 0.4 | 8.2 | 4.8 |
| small ResNet, mean pool | Cab Franc | 3.2 | 224.2 | 8.0 | 14.6 |
| small ResNet, mean pool | Chardonnay | 2.8 | 0.0 | 241.8 | 5.4 |
| small ResNet, mean pool | Vidal | 8.4 | 30.2 | 10.8 | 200.6 |
