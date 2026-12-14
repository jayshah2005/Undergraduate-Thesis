# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, attention pool | 0.884 [0.870, 0.898] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.940 | 0.987 |
| small ResNet + ECA, attention pool | Cab Franc | 0.840 | 0.817 |
| small ResNet + ECA, attention pool | Chardonnay | 0.956 | 0.992 |
| small ResNet + ECA, attention pool | Vidal | 0.800 | 0.758 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 233 | 0 | 1 | 14 |
| small ResNet + ECA, attention pool | Cab Franc | 0 | 210 | 1 | 39 |
| small ResNet + ECA, attention pool | Chardonnay | 0 | 0 | 239 | 11 |
| small ResNet + ECA, attention pool | Vidal | 3 | 47 | 0 | 200 |
