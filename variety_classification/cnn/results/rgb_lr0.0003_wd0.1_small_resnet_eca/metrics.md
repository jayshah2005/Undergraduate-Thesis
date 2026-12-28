# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.878 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.893 ± 0.060 | 0.898 ± 0.031 |
| small ResNet + ECA, mean pool | Cab Franc | 0.880 ± 0.020 | 0.876 ± 0.038 |
| small ResNet + ECA, mean pool | Chardonnay | 0.957 ± 0.009 | 0.881 ± 0.058 |
| small ResNet + ECA, mean pool | Vidal | 0.782 ± 0.034 | 0.858 ± 0.013 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 221.4 | 0.2 | 16.8 | 9.6 |
| small ResNet + ECA, mean pool | Cab Franc | 4.4 | 220.0 | 8.6 | 17.0 |
| small ResNet + ECA, mean pool | Chardonnay | 5.0 | 0.2 | 239.2 | 5.6 |
| small ResNet + ECA, mean pool | Vidal | 15.6 | 31.2 | 7.8 | 195.4 |
