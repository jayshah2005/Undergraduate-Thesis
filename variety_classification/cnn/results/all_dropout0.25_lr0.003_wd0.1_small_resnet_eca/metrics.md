# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.876 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.972 ± 0.024 | 0.952 ± 0.082 |
| small ResNet + ECA, mean pool | Cab Franc | 0.802 ± 0.033 | 0.835 ± 0.081 |
| small ResNet + ECA, mean pool | Chardonnay | 0.932 ± 0.084 | 0.981 ± 0.026 |
| small ResNet + ECA, mean pool | Vidal | 0.800 ± 0.036 | 0.764 ± 0.060 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 241.0 | 0.0 | 0.0 | 7.0 |
| small ResNet + ECA, mean pool | Cab Franc | 2.4 | 200.4 | 3.4 | 43.8 |
| small ResNet + ECA, mean pool | Chardonnay | 0.4 | 4.0 | 233.0 | 12.6 |
| small ResNet + ECA, mean pool | Vidal | 11.2 | 37.4 | 1.4 | 200.0 |
