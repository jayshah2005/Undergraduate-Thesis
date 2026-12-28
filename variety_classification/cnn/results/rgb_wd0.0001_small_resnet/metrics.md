# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.894 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.904 ± 0.057 | 0.923 ± 0.034 |
| small ResNet, mean pool | Cab Franc | 0.894 ± 0.015 | 0.890 ± 0.034 |
| small ResNet, mean pool | Chardonnay | 0.958 ± 0.010 | 0.876 ± 0.041 |
| small ResNet, mean pool | Vidal | 0.822 ± 0.022 | 0.893 ± 0.009 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 224.2 | 1.4 | 16.6 | 5.8 |
| small ResNet, mean pool | Cab Franc | 5.0 | 223.4 | 8.0 | 13.6 |
| small ResNet, mean pool | Chardonnay | 5.4 | 0.0 | 239.4 | 5.2 |
| small ResNet, mean pool | Vidal | 8.4 | 26.6 | 9.6 | 205.4 |
