# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.905 [0.893, 0.917] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 1.000 | 0.980 |
| small ResNet + ECA, mean pool | Cab Franc | 0.836 | 0.833 |
| small ResNet + ECA, mean pool | Chardonnay | 0.976 | 0.988 |
| small ResNet + ECA, mean pool | Vidal | 0.808 | 0.818 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 248 | 0 | 0 | 0 |
| small ResNet + ECA, mean pool | Cab Franc | 0 | 209 | 2 | 39 |
| small ResNet + ECA, mean pool | Chardonnay | 0 | 0 | 244 | 6 |
| small ResNet + ECA, mean pool | Vidal | 5 | 42 | 1 | 202 |
