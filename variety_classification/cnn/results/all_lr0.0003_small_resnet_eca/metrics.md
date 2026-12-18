# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.881 ± 0.011 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.957 ± 0.034 | 0.949 ± 0.037 |
| small ResNet + ECA, mean pool | Cab Franc | 0.818 ± 0.030 | 0.823 ± 0.034 |
| small ResNet + ECA, mean pool | Chardonnay | 0.982 ± 0.023 | 0.921 ± 0.040 |
| small ResNet + ECA, mean pool | Vidal | 0.766 ± 0.023 | 0.828 ± 0.046 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 237.4 | 0.0 | 5.6 | 5.0 |
| small ResNet + ECA, mean pool | Cab Franc | 0.8 | 204.4 | 12.2 | 32.6 |
| small ResNet + ECA, mean pool | Chardonnay | 0.4 | 1.2 | 245.6 | 2.8 |
| small ResNet + ECA, mean pool | Vidal | 11.6 | 43.0 | 3.8 | 191.6 |
