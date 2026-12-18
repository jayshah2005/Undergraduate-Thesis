# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.872 ± 0.024 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.885 ± 0.106 | 0.992 ± 0.011 |
| small ResNet + ECA, mean pool | Cab Franc | 0.850 ± 0.068 | 0.794 ± 0.071 |
| small ResNet + ECA, mean pool | Chardonnay | 0.931 ± 0.073 | 0.956 ± 0.031 |
| small ResNet + ECA, mean pool | Vidal | 0.822 ± 0.049 | 0.802 ± 0.120 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 219.6 | 11.0 | 3.6 | 13.8 |
| small ResNet + ECA, mean pool | Cab Franc | 0.0 | 212.4 | 6.0 | 31.6 |
| small ResNet + ECA, mean pool | Chardonnay | 0.8 | 4.2 | 232.8 | 12.2 |
| small ResNet + ECA, mean pool | Vidal | 1.0 | 42.0 | 1.6 | 205.4 |
