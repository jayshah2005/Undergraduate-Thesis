# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.898 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.940 ± 0.018 | 0.906 ± 0.032 |
| small ResNet + ECA, mean pool | Cab Franc | 0.898 ± 0.021 | 0.892 ± 0.037 |
| small ResNet + ECA, mean pool | Chardonnay | 0.962 ± 0.013 | 0.911 ± 0.014 |
| small ResNet + ECA, mean pool | Vidal | 0.794 ± 0.052 | 0.883 ± 0.019 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 233.0 | 1.6 | 6.4 | 7.0 |
| small ResNet + ECA, mean pool | Cab Franc | 3.2 | 224.6 | 8.6 | 13.6 |
| small ResNet + ECA, mean pool | Chardonnay | 3.8 | 0.2 | 240.4 | 5.6 |
| small ResNet + ECA, mean pool | Vidal | 17.6 | 25.6 | 8.4 | 198.4 |
