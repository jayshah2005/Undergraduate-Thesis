# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.904 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.982 ± 0.012 | 0.898 ± 0.091 |
| small ResNet + ECA, attention pool | Cab Franc | 0.834 ± 0.021 | 0.920 ± 0.068 |
| small ResNet + ECA, attention pool | Chardonnay | 0.977 ± 0.021 | 0.984 ± 0.012 |
| small ResNet + ECA, attention pool | Vidal | 0.824 ± 0.059 | 0.834 ± 0.059 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 243.6 | 0.0 | 0.6 | 3.8 |
| small ResNet + ECA, attention pool | Cab Franc | 6.0 | 208.4 | 2.6 | 33.0 |
| small ResNet + ECA, attention pool | Chardonnay | 0.2 | 0.2 | 244.2 | 5.4 |
| small ResNet + ECA, attention pool | Vidal | 24.0 | 19.2 | 0.8 | 206.0 |
