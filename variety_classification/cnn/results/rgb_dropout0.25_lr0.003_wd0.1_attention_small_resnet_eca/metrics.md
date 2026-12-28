# Variety CNN: small ResNet + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.857 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.823 ± 0.077 | 0.887 ± 0.037 |
| small ResNet + ECA, attention pool | Cab Franc | 0.848 ± 0.009 | 0.866 ± 0.039 |
| small ResNet + ECA, attention pool | Chardonnay | 0.956 ± 0.015 | 0.860 ± 0.061 |
| small ResNet + ECA, attention pool | Vidal | 0.800 ± 0.031 | 0.823 ± 0.030 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 204.2 | 4.8 | 23.6 | 15.4 |
| small ResNet + ECA, attention pool | Cab Franc | 9.2 | 212.0 | 8.6 | 20.2 |
| small ResNet + ECA, attention pool | Chardonnay | 3.2 | 0.2 | 239.0 | 7.6 |
| small ResNet + ECA, attention pool | Vidal | 13.6 | 28.4 | 8.0 | 200.0 |
