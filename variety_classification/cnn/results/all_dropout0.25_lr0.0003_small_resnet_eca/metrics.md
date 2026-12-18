# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.898 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.965 ± 0.032 | 0.975 ± 0.019 |
| small ResNet + ECA, mean pool | Cab Franc | 0.818 ± 0.069 | 0.862 ± 0.062 |
| small ResNet + ECA, mean pool | Chardonnay | 0.989 ± 0.006 | 0.931 ± 0.058 |
| small ResNet + ECA, mean pool | Vidal | 0.822 ± 0.032 | 0.835 ± 0.056 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 239.4 | 0.0 | 2.0 | 6.6 |
| small ResNet + ECA, mean pool | Cab Franc | 0.0 | 204.4 | 12.8 | 32.8 |
| small ResNet + ECA, mean pool | Chardonnay | 0.0 | 0.6 | 247.2 | 2.2 |
| small ResNet + ECA, mean pool | Vidal | 6.2 | 33.8 | 4.4 | 205.6 |
