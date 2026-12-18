# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.890 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.956 ± 0.049 | 0.934 ± 0.068 |
| small ResNet + ECA, mean pool | Cab Franc | 0.818 ± 0.070 | 0.891 ± 0.063 |
| small ResNet + ECA, mean pool | Chardonnay | 0.986 ± 0.010 | 0.933 ± 0.102 |
| small ResNet + ECA, mean pool | Vidal | 0.799 ± 0.005 | 0.824 ± 0.067 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 237.0 | 0.0 | 5.8 | 5.2 |
| small ResNet + ECA, mean pool | Cab Franc | 0.6 | 204.4 | 9.2 | 35.8 |
| small ResNet + ECA, mean pool | Chardonnay | 0.2 | 0.2 | 246.6 | 3.0 |
| small ResNet + ECA, mean pool | Vidal | 17.8 | 26.6 | 5.8 | 199.8 |
