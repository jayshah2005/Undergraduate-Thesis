# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.882 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.954 ± 0.049 | 0.967 ± 0.045 |
| small ResNet + ECA, mean pool | Cab Franc | 0.806 ± 0.060 | 0.822 ± 0.016 |
| small ResNet + ECA, mean pool | Chardonnay | 0.986 ± 0.007 | 0.933 ± 0.028 |
| small ResNet + ECA, mean pool | Vidal | 0.783 ± 0.025 | 0.805 ± 0.036 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 236.6 | 0.2 | 4.2 | 7.0 |
| small ResNet + ECA, mean pool | Cab Franc | 0.0 | 201.6 | 10.8 | 37.6 |
| small ResNet + ECA, mean pool | Chardonnay | 0.2 | 0.2 | 246.6 | 3.0 |
| small ResNet + ECA, mean pool | Vidal | 8.0 | 43.4 | 2.8 | 195.8 |
