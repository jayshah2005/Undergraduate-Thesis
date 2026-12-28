# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.890 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.899 ± 0.042 | 0.915 ± 0.030 |
| small ResNet, mean pool | Cab Franc | 0.894 ± 0.023 | 0.889 ± 0.018 |
| small ResNet, mean pool | Chardonnay | 0.958 ± 0.017 | 0.876 ± 0.048 |
| small ResNet, mean pool | Vidal | 0.810 ± 0.048 | 0.886 ± 0.010 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 223.0 | 0.6 | 16.8 | 7.6 |
| small ResNet, mean pool | Cab Franc | 4.4 | 223.6 | 9.0 | 13.0 |
| small ResNet, mean pool | Chardonnay | 4.8 | 0.2 | 239.6 | 5.4 |
| small ResNet, mean pool | Vidal | 11.4 | 27.2 | 9.0 | 202.4 |
