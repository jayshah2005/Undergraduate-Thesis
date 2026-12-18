# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.883 ± 0.028 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.931 ± 0.041 | 0.955 ± 0.044 |
| small ResNet + ECA, mean pool | Cab Franc | 0.823 ± 0.051 | 0.881 ± 0.067 |
| small ResNet + ECA, mean pool | Chardonnay | 0.944 ± 0.064 | 0.920 ± 0.069 |
| small ResNet + ECA, mean pool | Vidal | 0.834 ± 0.073 | 0.800 ± 0.072 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 230.8 | 0.0 | 6.2 | 11.0 |
| small ResNet + ECA, mean pool | Cab Franc | 0.0 | 205.8 | 11.4 | 32.8 |
| small ResNet + ECA, mean pool | Chardonnay | 2.0 | 1.0 | 236.0 | 11.0 |
| small ResNet + ECA, mean pool | Vidal | 9.0 | 28.2 | 4.2 | 208.6 |
