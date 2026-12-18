# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.892 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.947 ± 0.048 | 0.981 ± 0.015 |
| small ResNet + ECA, attention pool | Cab Franc | 0.849 ± 0.031 | 0.823 ± 0.041 |
| small ResNet + ECA, attention pool | Chardonnay | 0.966 ± 0.033 | 0.956 ± 0.048 |
| small ResNet + ECA, attention pool | Vidal | 0.806 ± 0.055 | 0.817 ± 0.032 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 234.8 | 0.0 | 8.6 | 4.6 |
| small ResNet + ECA, attention pool | Cab Franc | 0.4 | 212.2 | 1.8 | 35.6 |
| small ResNet + ECA, attention pool | Chardonnay | 0.8 | 2.2 | 241.6 | 5.4 |
| small ResNet + ECA, attention pool | Vidal | 3.4 | 44.2 | 1.0 | 201.4 |
