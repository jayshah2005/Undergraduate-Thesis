# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.873 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.872 ± 0.065 | 0.900 ± 0.034 |
| small ResNet + ECA, attention pool | Cab Franc | 0.862 ± 0.024 | 0.878 ± 0.028 |
| small ResNet + ECA, attention pool | Chardonnay | 0.956 ± 0.009 | 0.874 ± 0.038 |
| small ResNet + ECA, attention pool | Vidal | 0.804 ± 0.032 | 0.845 ± 0.032 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 216.2 | 1.6 | 18.0 | 12.2 |
| small ResNet + ECA, attention pool | Cab Franc | 6.2 | 215.4 | 8.8 | 19.6 |
| small ResNet + ECA, attention pool | Chardonnay | 5.8 | 0.0 | 239.0 | 5.2 |
| small ResNet + ECA, attention pool | Vidal | 12.4 | 28.6 | 8.0 | 201.0 |
