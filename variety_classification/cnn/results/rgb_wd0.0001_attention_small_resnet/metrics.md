# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.874 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.869 ± 0.069 | 0.904 ± 0.020 |
| small ResNet, attention pool | Cab Franc | 0.868 ± 0.035 | 0.890 ± 0.041 |
| small ResNet, attention pool | Chardonnay | 0.949 ± 0.012 | 0.868 ± 0.044 |
| small ResNet, attention pool | Vidal | 0.811 ± 0.050 | 0.840 ± 0.019 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 215.6 | 1.4 | 20.8 | 10.2 |
| small ResNet, attention pool | Cab Franc | 5.8 | 217.0 | 5.8 | 21.4 |
| small ResNet, attention pool | Chardonnay | 5.8 | 0.0 | 237.2 | 7.0 |
| small ResNet, attention pool | Vidal | 11.4 | 25.8 | 10.0 | 202.8 |
