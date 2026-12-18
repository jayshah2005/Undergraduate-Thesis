# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.892 ± 0.025 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.930 ± 0.050 | 0.992 ± 0.014 |
| small ResNet + ECA, attention pool | Cab Franc | 0.825 ± 0.057 | 0.859 ± 0.081 |
| small ResNet + ECA, attention pool | Chardonnay | 0.972 ± 0.027 | 0.948 ± 0.068 |
| small ResNet + ECA, attention pool | Vidal | 0.842 ± 0.080 | 0.797 ± 0.066 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 230.6 | 1.4 | 5.4 | 10.6 |
| small ResNet + ECA, attention pool | Cab Franc | 0.2 | 206.2 | 5.2 | 38.4 |
| small ResNet + ECA, attention pool | Chardonnay | 0.0 | 1.2 | 243.0 | 5.8 |
| small ResNet + ECA, attention pool | Vidal | 1.8 | 33.8 | 4.0 | 210.4 |
