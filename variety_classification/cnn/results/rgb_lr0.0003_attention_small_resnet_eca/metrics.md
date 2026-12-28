# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.878 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.885 ± 0.039 | 0.912 ± 0.032 |
| small ResNet + ECA, attention pool | Cab Franc | 0.883 ± 0.023 | 0.881 ± 0.032 |
| small ResNet + ECA, attention pool | Chardonnay | 0.944 ± 0.009 | 0.874 ± 0.021 |
| small ResNet + ECA, attention pool | Vidal | 0.801 ± 0.052 | 0.849 ± 0.033 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 219.4 | 0.6 | 19.6 | 8.4 |
| small ResNet + ECA, attention pool | Cab Franc | 4.0 | 220.8 | 6.6 | 18.6 |
| small ResNet + ECA, attention pool | Chardonnay | 5.0 | 0.0 | 236.0 | 9.0 |
| small ResNet + ECA, attention pool | Vidal | 12.2 | 29.6 | 8.0 | 200.2 |
