# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.879 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.915 ± 0.034 | 0.895 ± 0.038 |
| small ResNet + ECA, attention pool | Cab Franc | 0.882 ± 0.010 | 0.887 ± 0.033 |
| small ResNet + ECA, attention pool | Chardonnay | 0.938 ± 0.010 | 0.870 ± 0.033 |
| small ResNet + ECA, attention pool | Vidal | 0.782 ± 0.039 | 0.866 ± 0.015 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 226.8 | 0.0 | 16.4 | 4.8 |
| small ResNet + ECA, attention pool | Cab Franc | 5.8 | 220.6 | 6.0 | 17.6 |
| small ResNet + ECA, attention pool | Chardonnay | 7.6 | 0.2 | 234.4 | 7.8 |
| small ResNet + ECA, attention pool | Vidal | 13.2 | 28.2 | 13.0 | 195.6 |
