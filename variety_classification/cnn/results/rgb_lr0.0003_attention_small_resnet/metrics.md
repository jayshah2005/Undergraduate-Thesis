# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.893 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.938 ± 0.015 | 0.924 ± 0.023 |
| small ResNet, attention pool | Cab Franc | 0.863 ± 0.043 | 0.885 ± 0.061 |
| small ResNet, attention pool | Chardonnay | 0.956 ± 0.011 | 0.890 ± 0.043 |
| small ResNet, attention pool | Vidal | 0.814 ± 0.073 | 0.876 ± 0.018 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 232.6 | 1.4 | 8.4 | 5.6 |
| small ResNet, attention pool | Cab Franc | 5.8 | 215.8 | 13.0 | 15.4 |
| small ResNet, attention pool | Chardonnay | 3.2 | 0.0 | 239.0 | 7.8 |
| small ResNet, attention pool | Vidal | 10.2 | 27.6 | 8.6 | 203.6 |
