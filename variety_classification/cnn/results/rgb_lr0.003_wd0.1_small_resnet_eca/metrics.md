# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.881 ± 0.025 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.922 ± 0.036 | 0.924 ± 0.031 |
| small ResNet + ECA, mean pool | Cab Franc | 0.852 ± 0.051 | 0.865 ± 0.038 |
| small ResNet + ECA, mean pool | Chardonnay | 0.958 ± 0.013 | 0.873 ± 0.060 |
| small ResNet + ECA, mean pool | Vidal | 0.792 ± 0.036 | 0.868 ± 0.032 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 228.6 | 1.8 | 9.4 | 8.2 |
| small ResNet + ECA, mean pool | Cab Franc | 6.4 | 213.0 | 14.8 | 15.8 |
| small ResNet + ECA, mean pool | Chardonnay | 3.8 | 0.4 | 239.6 | 6.2 |
| small ResNet + ECA, mean pool | Vidal | 8.8 | 31.6 | 11.6 | 198.0 |
