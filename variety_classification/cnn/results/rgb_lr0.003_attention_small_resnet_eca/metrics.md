# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.877 ± 0.024 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.895 ± 0.035 | 0.905 ± 0.047 |
| small ResNet + ECA, attention pool | Cab Franc | 0.872 ± 0.014 | 0.877 ± 0.022 |
| small ResNet + ECA, attention pool | Chardonnay | 0.964 ± 0.016 | 0.869 ± 0.033 |
| small ResNet + ECA, attention pool | Vidal | 0.775 ± 0.063 | 0.858 ± 0.035 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 222.0 | 0.8 | 15.4 | 9.8 |
| small ResNet + ECA, attention pool | Cab Franc | 5.0 | 218.0 | 10.4 | 16.6 |
| small ResNet + ECA, attention pool | Chardonnay | 3.2 | 0.2 | 241.0 | 5.6 |
| small ResNet + ECA, attention pool | Vidal | 15.4 | 29.8 | 11.0 | 193.8 |
