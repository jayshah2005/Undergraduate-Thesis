# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.877 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.896 ± 0.034 | 0.912 ± 0.023 |
| small ResNet + ECA, attention pool | Cab Franc | 0.885 ± 0.014 | 0.876 ± 0.038 |
| small ResNet + ECA, attention pool | Chardonnay | 0.952 ± 0.019 | 0.864 ± 0.027 |
| small ResNet + ECA, attention pool | Vidal | 0.776 ± 0.042 | 0.860 ± 0.013 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 222.2 | 0.8 | 17.2 | 7.8 |
| small ResNet + ECA, attention pool | Cab Franc | 4.0 | 221.2 | 7.2 | 17.6 |
| small ResNet + ECA, attention pool | Chardonnay | 4.6 | 1.0 | 238.0 | 6.4 |
| small ResNet + ECA, attention pool | Vidal | 12.8 | 30.0 | 13.2 | 194.0 |
