# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.885 ± 0.023 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.960 ± 0.036 | 0.923 ± 0.070 |
| small ResNet + ECA, mean pool | Cab Franc | 0.833 ± 0.039 | 0.896 ± 0.064 |
| small ResNet + ECA, mean pool | Chardonnay | 0.937 ± 0.080 | 0.950 ± 0.025 |
| small ResNet + ECA, mean pool | Vidal | 0.811 ± 0.050 | 0.791 ± 0.087 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 238.2 | 0.0 | 1.4 | 8.4 |
| small ResNet + ECA, mean pool | Cab Franc | 0.8 | 208.2 | 6.8 | 34.2 |
| small ResNet + ECA, mean pool | Chardonnay | 0.4 | 1.8 | 234.2 | 13.6 |
| small ResNet + ECA, mean pool | Vidal | 19.8 | 23.0 | 4.4 | 202.8 |
