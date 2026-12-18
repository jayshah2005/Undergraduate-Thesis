# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.902 ± 0.009 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.981 ± 0.005 | 0.946 ± 0.031 |
| small ResNet + ECA, attention pool | Cab Franc | 0.866 ± 0.064 | 0.860 ± 0.059 |
| small ResNet + ECA, attention pool | Chardonnay | 0.966 ± 0.034 | 0.948 ± 0.055 |
| small ResNet + ECA, attention pool | Vidal | 0.798 ± 0.015 | 0.865 ± 0.051 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 243.2 | 0.0 | 0.8 | 4.0 |
| small ResNet + ECA, attention pool | Cab Franc | 0.2 | 216.4 | 10.2 | 23.2 |
| small ResNet + ECA, attention pool | Chardonnay | 0.0 | 4.0 | 241.4 | 4.6 |
| small ResNet + ECA, attention pool | Vidal | 13.8 | 33.2 | 3.4 | 199.6 |
