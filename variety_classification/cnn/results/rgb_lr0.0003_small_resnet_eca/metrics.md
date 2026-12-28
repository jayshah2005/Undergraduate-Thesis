# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.884 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.898 ± 0.066 | 0.903 ± 0.012 |
| small ResNet + ECA, mean pool | Cab Franc | 0.897 ± 0.025 | 0.886 ± 0.040 |
| small ResNet + ECA, mean pool | Chardonnay | 0.946 ± 0.010 | 0.886 ± 0.045 |
| small ResNet + ECA, mean pool | Vidal | 0.794 ± 0.040 | 0.861 ± 0.025 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 222.8 | 0.6 | 15.2 | 9.4 |
| small ResNet + ECA, mean pool | Cab Franc | 4.2 | 224.2 | 5.6 | 16.0 |
| small ResNet + ECA, mean pool | Chardonnay | 6.8 | 0.2 | 236.4 | 6.6 |
| small ResNet + ECA, mean pool | Vidal | 12.8 | 28.4 | 10.2 | 198.6 |
