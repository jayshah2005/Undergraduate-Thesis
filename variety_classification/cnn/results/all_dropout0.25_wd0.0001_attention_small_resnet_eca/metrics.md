# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.897 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.932 ± 0.100 | 0.938 ± 0.073 |
| small ResNet + ECA, attention pool | Cab Franc | 0.864 ± 0.032 | 0.874 ± 0.078 |
| small ResNet + ECA, attention pool | Chardonnay | 0.973 ± 0.022 | 0.966 ± 0.026 |
| small ResNet + ECA, attention pool | Vidal | 0.818 ± 0.087 | 0.840 ± 0.100 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 231.2 | 0.0 | 2.0 | 14.8 |
| small ResNet + ECA, attention pool | Cab Franc | 3.8 | 216.0 | 5.0 | 25.2 |
| small ResNet + ECA, attention pool | Chardonnay | 1.6 | 0.8 | 243.2 | 4.4 |
| small ResNet + ECA, attention pool | Vidal | 11.8 | 31.8 | 1.8 | 204.6 |
