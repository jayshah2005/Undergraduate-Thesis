# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.909 [0.900, 0.918] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.992 | 0.939 |
| small ResNet + ECA, mean pool | Cab Franc | 0.836 | 0.874 |
| small ResNet + ECA, mean pool | Chardonnay | 1.000 | 0.984 |
| small ResNet + ECA, mean pool | Vidal | 0.808 | 0.831 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 246 | 0 | 0 | 2 |
| small ResNet + ECA, mean pool | Cab Franc | 0 | 209 | 2 | 39 |
| small ResNet + ECA, mean pool | Chardonnay | 0 | 0 | 250 | 0 |
| small ResNet + ECA, mean pool | Vidal | 16 | 30 | 2 | 202 |
