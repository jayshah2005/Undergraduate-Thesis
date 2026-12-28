# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.886 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.891 ± 0.050 | 0.914 ± 0.040 |
| small ResNet, attention pool | Cab Franc | 0.874 ± 0.043 | 0.906 ± 0.047 |
| small ResNet, attention pool | Chardonnay | 0.950 ± 0.019 | 0.855 ± 0.049 |
| small ResNet, attention pool | Vidal | 0.829 ± 0.053 | 0.879 ± 0.007 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 221.0 | 1.0 | 18.0 | 8.0 |
| small ResNet, attention pool | Cab Franc | 6.6 | 218.4 | 10.2 | 14.8 |
| small ResNet, attention pool | Chardonnay | 6.4 | 0.6 | 237.4 | 5.6 |
| small ResNet, attention pool | Vidal | 8.0 | 22.0 | 12.8 | 207.2 |
