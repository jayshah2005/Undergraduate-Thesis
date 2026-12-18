# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.908 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.955 ± 0.039 | 0.961 ± 0.037 |
| small ResNet + ECA, attention pool | Cab Franc | 0.866 ± 0.024 | 0.869 ± 0.024 |
| small ResNet + ECA, attention pool | Chardonnay | 0.983 ± 0.015 | 0.976 ± 0.023 |
| small ResNet + ECA, attention pool | Vidal | 0.826 ± 0.047 | 0.829 ± 0.024 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 236.8 | 0.0 | 3.0 | 8.2 |
| small ResNet + ECA, attention pool | Cab Franc | 0.6 | 216.6 | 1.6 | 31.2 |
| small ResNet + ECA, attention pool | Chardonnay | 0.4 | 0.4 | 245.8 | 3.4 |
| small ResNet + ECA, attention pool | Vidal | 9.2 | 32.6 | 1.6 | 206.6 |
