# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.885 ± 0.022 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.886 ± 0.052 | 0.917 ± 0.035 |
| small ResNet + ECA, mean pool | Cab Franc | 0.896 ± 0.032 | 0.885 ± 0.033 |
| small ResNet + ECA, mean pool | Chardonnay | 0.951 ± 0.010 | 0.878 ± 0.043 |
| small ResNet + ECA, mean pool | Vidal | 0.807 ± 0.044 | 0.864 ± 0.025 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 219.8 | 0.4 | 18.2 | 9.6 |
| small ResNet + ECA, mean pool | Cab Franc | 4.0 | 224.0 | 6.0 | 16.0 |
| small ResNet + ECA, mean pool | Chardonnay | 5.6 | 0.4 | 237.8 | 6.2 |
| small ResNet + ECA, mean pool | Vidal | 10.2 | 28.6 | 9.4 | 201.8 |
