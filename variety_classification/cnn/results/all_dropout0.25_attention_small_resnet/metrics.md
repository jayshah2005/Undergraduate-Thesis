# Variety CNN: small ResNet, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.888 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.957 ± 0.041 | 0.930 ± 0.062 |
| small ResNet, attention pool | Cab Franc | 0.831 ± 0.019 | 0.867 ± 0.056 |
| small ResNet, attention pool | Chardonnay | 0.978 ± 0.018 | 0.969 ± 0.012 |
| small ResNet, attention pool | Vidal | 0.786 ± 0.015 | 0.791 ± 0.043 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 237.4 | 0.0 | 3.6 | 7.0 |
| small ResNet, attention pool | Cab Franc | 0.2 | 207.8 | 1.6 | 40.4 |
| small ResNet, attention pool | Chardonnay | 0.2 | 0.2 | 244.4 | 5.2 |
| small ResNet, attention pool | Vidal | 18.4 | 32.6 | 2.6 | 196.4 |
