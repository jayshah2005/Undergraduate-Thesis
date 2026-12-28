# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.884 ± 0.028 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.878 ± 0.066 | 0.920 ± 0.034 |
| small ResNet, attention pool | Cab Franc | 0.895 ± 0.041 | 0.892 ± 0.016 |
| small ResNet, attention pool | Chardonnay | 0.964 ± 0.009 | 0.867 ± 0.058 |
| small ResNet, attention pool | Vidal | 0.799 ± 0.034 | 0.863 ± 0.027 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 217.8 | 1.2 | 16.0 | 13.0 |
| small ResNet, attention pool | Cab Franc | 3.4 | 223.8 | 9.8 | 13.0 |
| small ResNet, attention pool | Chardonnay | 3.0 | 0.2 | 241.0 | 5.8 |
| small ResNet, attention pool | Vidal | 12.2 | 25.8 | 12.2 | 199.8 |
