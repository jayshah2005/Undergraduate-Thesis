# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.879 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.885 ± 0.055 | 0.914 ± 0.015 |
| small ResNet + ECA, attention pool | Cab Franc | 0.870 ± 0.019 | 0.887 ± 0.023 |
| small ResNet + ECA, attention pool | Chardonnay | 0.964 ± 0.006 | 0.884 ± 0.029 |
| small ResNet + ECA, attention pool | Vidal | 0.798 ± 0.037 | 0.835 ± 0.036 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 219.4 | 0.4 | 13.4 | 14.8 |
| small ResNet + ECA, attention pool | Cab Franc | 5.2 | 217.6 | 7.2 | 20.0 |
| small ResNet + ECA, attention pool | Chardonnay | 3.6 | 0.0 | 241.0 | 5.4 |
| small ResNet + ECA, attention pool | Vidal | 11.8 | 27.4 | 11.4 | 199.4 |
