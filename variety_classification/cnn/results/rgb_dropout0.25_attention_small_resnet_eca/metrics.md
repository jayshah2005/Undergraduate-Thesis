# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.883 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.882 ± 0.054 | 0.927 ± 0.022 |
| small ResNet + ECA, attention pool | Cab Franc | 0.897 ± 0.012 | 0.858 ± 0.026 |
| small ResNet + ECA, attention pool | Chardonnay | 0.964 ± 0.018 | 0.879 ± 0.027 |
| small ResNet + ECA, attention pool | Vidal | 0.789 ± 0.028 | 0.873 ± 0.025 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 218.8 | 3.2 | 18.2 | 7.8 |
| small ResNet + ECA, attention pool | Cab Franc | 4.6 | 224.2 | 4.8 | 16.4 |
| small ResNet + ECA, attention pool | Chardonnay | 4.2 | 0.2 | 241.0 | 4.6 |
| small ResNet + ECA, attention pool | Vidal | 8.4 | 34.0 | 10.4 | 197.2 |
