# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.890 ± 0.029 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.930 ± 0.058 | 0.891 ± 0.035 |
| small ResNet, mean pool | Cab Franc | 0.880 ± 0.010 | 0.915 ± 0.045 |
| small ResNet, mean pool | Chardonnay | 0.948 ± 0.012 | 0.897 ± 0.047 |
| small ResNet, mean pool | Vidal | 0.803 ± 0.066 | 0.861 ± 0.038 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 230.6 | 0.2 | 8.2 | 9.0 |
| small ResNet, mean pool | Cab Franc | 5.8 | 220.0 | 7.4 | 16.8 |
| small ResNet, mean pool | Chardonnay | 6.6 | 0.0 | 237.0 | 6.4 |
| small ResNet, mean pool | Vidal | 16.0 | 20.8 | 12.4 | 200.8 |
