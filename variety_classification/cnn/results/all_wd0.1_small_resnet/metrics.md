# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.885 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.927 ± 0.061 | 0.990 ± 0.009 |
| small ResNet, mean pool | Cab Franc | 0.814 ± 0.064 | 0.858 ± 0.060 |
| small ResNet, mean pool | Chardonnay | 0.967 ± 0.030 | 0.956 ± 0.020 |
| small ResNet, mean pool | Vidal | 0.832 ± 0.076 | 0.767 ± 0.072 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 230.0 | 0.0 | 2.8 | 15.2 |
| small ResNet, mean pool | Cab Franc | 0.0 | 203.6 | 3.2 | 43.2 |
| small ResNet, mean pool | Chardonnay | 0.2 | 0.2 | 241.8 | 7.8 |
| small ResNet, mean pool | Vidal | 2.2 | 34.6 | 5.2 | 208.0 |
