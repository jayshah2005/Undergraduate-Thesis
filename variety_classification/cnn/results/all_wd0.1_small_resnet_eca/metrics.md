# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.880 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.986 ± 0.008 | 0.953 ± 0.041 |
| small ResNet + ECA, mean pool | Cab Franc | 0.829 ± 0.016 | 0.841 ± 0.045 |
| small ResNet + ECA, mean pool | Chardonnay | 0.911 ± 0.058 | 0.981 ± 0.011 |
| small ResNet + ECA, mean pool | Vidal | 0.796 ± 0.008 | 0.762 ± 0.047 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 244.6 | 0.0 | 1.0 | 2.4 |
| small ResNet + ECA, mean pool | Cab Franc | 1.2 | 207.2 | 1.6 | 40.0 |
| small ResNet + ECA, mean pool | Chardonnay | 0.2 | 1.6 | 227.8 | 20.4 |
| small ResNet + ECA, mean pool | Vidal | 11.0 | 38.2 | 1.8 | 199.0 |
