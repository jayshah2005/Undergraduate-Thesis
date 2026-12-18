# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.890 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.982 ± 0.016 | 0.983 ± 0.018 |
| small ResNet + ECA, mean pool | Cab Franc | 0.834 ± 0.052 | 0.848 ± 0.054 |
| small ResNet + ECA, mean pool | Chardonnay | 0.897 ± 0.073 | 0.993 ± 0.003 |
| small ResNet + ECA, mean pool | Vidal | 0.848 ± 0.034 | 0.764 ± 0.016 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 243.6 | 0.0 | 0.0 | 4.4 |
| small ResNet + ECA, mean pool | Cab Franc | 0.0 | 208.6 | 1.4 | 40.0 |
| small ResNet + ECA, mean pool | Chardonnay | 0.0 | 4.8 | 224.2 | 21.0 |
| small ResNet + ECA, mean pool | Vidal | 4.4 | 33.4 | 0.2 | 212.0 |
