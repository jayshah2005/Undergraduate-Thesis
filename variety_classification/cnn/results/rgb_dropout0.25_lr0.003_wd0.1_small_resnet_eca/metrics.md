# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.894 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.948 ± 0.011 | 0.916 ± 0.018 |
| small ResNet + ECA, mean pool | Cab Franc | 0.879 ± 0.046 | 0.870 ± 0.027 |
| small ResNet + ECA, mean pool | Chardonnay | 0.956 ± 0.017 | 0.893 ± 0.052 |
| small ResNet + ECA, mean pool | Vidal | 0.791 ± 0.043 | 0.899 ± 0.016 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 235.2 | 2.0 | 5.6 | 5.2 |
| small ResNet + ECA, mean pool | Cab Franc | 4.6 | 219.8 | 13.4 | 12.2 |
| small ResNet + ECA, mean pool | Chardonnay | 5.4 | 0.6 | 239.0 | 5.0 |
| small ResNet + ECA, mean pool | Vidal | 11.6 | 30.2 | 10.4 | 197.8 |
