# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.886 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.952 ± 0.052 | 0.996 ± 0.009 |
| small ResNet + ECA, mean pool | Cab Franc | 0.838 ± 0.035 | 0.835 ± 0.036 |
| small ResNet + ECA, mean pool | Chardonnay | 0.921 ± 0.034 | 0.975 ± 0.028 |
| small ResNet + ECA, mean pool | Vidal | 0.835 ± 0.038 | 0.764 ± 0.041 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 236.0 | 0.0 | 4.4 | 7.6 |
| small ResNet + ECA, mean pool | Cab Franc | 0.0 | 209.4 | 1.4 | 39.2 |
| small ResNet + ECA, mean pool | Chardonnay | 0.0 | 1.8 | 230.2 | 18.0 |
| small ResNet + ECA, mean pool | Vidal | 1.0 | 40.0 | 0.2 | 208.8 |
