# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.877 ± 0.014 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.862 ± 0.039 | 0.921 ± 0.034 |
| small ResNet + ECA, attention pool | Cab Franc | 0.889 ± 0.011 | 0.877 ± 0.018 |
| small ResNet + ECA, attention pool | Chardonnay | 0.962 ± 0.013 | 0.870 ± 0.038 |
| small ResNet + ECA, attention pool | Vidal | 0.796 ± 0.038 | 0.847 ± 0.018 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 213.8 | 2.0 | 20.0 | 12.2 |
| small ResNet + ECA, attention pool | Cab Franc | 3.8 | 222.2 | 5.8 | 18.2 |
| small ResNet + ECA, attention pool | Chardonnay | 3.8 | 0.0 | 240.6 | 5.6 |
| small ResNet + ECA, attention pool | Vidal | 11.0 | 29.4 | 10.6 | 199.0 |
