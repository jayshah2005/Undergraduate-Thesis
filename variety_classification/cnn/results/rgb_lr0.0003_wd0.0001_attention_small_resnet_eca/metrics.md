# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.890 ± 0.026 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.900 ± 0.055 | 0.918 ± 0.033 |
| small ResNet + ECA, attention pool | Cab Franc | 0.894 ± 0.013 | 0.893 ± 0.022 |
| small ResNet + ECA, attention pool | Chardonnay | 0.946 ± 0.017 | 0.877 ± 0.052 |
| small ResNet + ECA, attention pool | Vidal | 0.822 ± 0.036 | 0.876 ± 0.011 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 223.2 | 0.4 | 20.4 | 4.0 |
| small ResNet + ECA, attention pool | Cab Franc | 3.2 | 223.4 | 5.8 | 17.6 |
| small ResNet + ECA, attention pool | Chardonnay | 6.0 | 0.0 | 236.6 | 7.4 |
| small ResNet + ECA, attention pool | Vidal | 10.6 | 26.4 | 7.6 | 205.4 |
