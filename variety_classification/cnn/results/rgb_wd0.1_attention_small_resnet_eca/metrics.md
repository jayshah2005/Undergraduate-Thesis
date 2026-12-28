# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.864 ± 0.026 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.860 ± 0.049 | 0.908 ± 0.049 |
| small ResNet + ECA, attention pool | Cab Franc | 0.849 ± 0.065 | 0.865 ± 0.026 |
| small ResNet + ECA, attention pool | Chardonnay | 0.956 ± 0.007 | 0.859 ± 0.026 |
| small ResNet + ECA, attention pool | Vidal | 0.789 ± 0.021 | 0.827 ± 0.044 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 213.4 | 1.4 | 22.6 | 10.6 |
| small ResNet + ECA, attention pool | Cab Franc | 5.0 | 212.2 | 8.0 | 24.8 |
| small ResNet + ECA, attention pool | Chardonnay | 4.6 | 0.2 | 239.0 | 6.2 |
| small ResNet + ECA, attention pool | Vidal | 12.4 | 31.6 | 8.8 | 197.2 |
