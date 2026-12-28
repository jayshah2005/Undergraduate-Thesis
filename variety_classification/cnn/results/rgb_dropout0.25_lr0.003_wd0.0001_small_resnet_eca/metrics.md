# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.889 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.927 ± 0.046 | 0.919 ± 0.025 |
| small ResNet + ECA, mean pool | Cab Franc | 0.870 ± 0.047 | 0.879 ± 0.037 |
| small ResNet + ECA, mean pool | Chardonnay | 0.963 ± 0.018 | 0.903 ± 0.016 |
| small ResNet + ECA, mean pool | Vidal | 0.794 ± 0.067 | 0.853 ± 0.029 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 229.8 | 0.6 | 6.4 | 11.2 |
| small ResNet + ECA, mean pool | Cab Franc | 4.6 | 217.6 | 9.0 | 18.8 |
| small ResNet + ECA, mean pool | Chardonnay | 4.4 | 0.4 | 240.8 | 4.4 |
| small ResNet + ECA, mean pool | Vidal | 11.4 | 29.6 | 10.4 | 198.6 |
