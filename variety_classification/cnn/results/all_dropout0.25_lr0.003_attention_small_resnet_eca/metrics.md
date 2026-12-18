# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.875 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.897 ± 0.108 | 0.942 ± 0.060 |
| small ResNet + ECA, attention pool | Cab Franc | 0.829 ± 0.028 | 0.866 ± 0.060 |
| small ResNet + ECA, attention pool | Chardonnay | 0.985 ± 0.015 | 0.964 ± 0.043 |
| small ResNet + ECA, attention pool | Vidal | 0.790 ± 0.086 | 0.752 ± 0.046 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 222.4 | 0.6 | 1.4 | 23.6 |
| small ResNet + ECA, attention pool | Cab Franc | 0.8 | 207.2 | 2.2 | 39.8 |
| small ResNet + ECA, attention pool | Chardonnay | 0.0 | 0.6 | 246.2 | 3.2 |
| small ResNet + ECA, attention pool | Vidal | 14.6 | 32.0 | 5.8 | 197.6 |
