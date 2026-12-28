# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.874 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.894 ± 0.027 | 0.911 ± 0.025 |
| small ResNet + ECA, attention pool | Cab Franc | 0.857 ± 0.015 | 0.881 ± 0.019 |
| small ResNet + ECA, attention pool | Chardonnay | 0.960 ± 0.014 | 0.852 ± 0.015 |
| small ResNet + ECA, attention pool | Vidal | 0.786 ± 0.051 | 0.857 ± 0.021 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 221.8 | 1.0 | 16.8 | 8.4 |
| small ResNet + ECA, attention pool | Cab Franc | 6.6 | 214.2 | 10.0 | 19.2 |
| small ResNet + ECA, attention pool | Chardonnay | 4.6 | 0.0 | 240.0 | 5.4 |
| small ResNet + ECA, attention pool | Vidal | 10.4 | 28.0 | 15.0 | 196.6 |
