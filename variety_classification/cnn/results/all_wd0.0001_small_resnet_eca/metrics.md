# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.913 [0.903, 0.923] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.992 | 1.000 |
| small ResNet + ECA, mean pool | Cab Franc | 0.872 | 0.820 |
| small ResNet + ECA, mean pool | Chardonnay | 0.980 | 0.988 |
| small ResNet + ECA, mean pool | Vidal | 0.808 | 0.849 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 246 | 0 | 0 | 2 |
| small ResNet + ECA, mean pool | Cab Franc | 0 | 218 | 3 | 29 |
| small ResNet + ECA, mean pool | Chardonnay | 0 | 0 | 245 | 5 |
| small ResNet + ECA, mean pool | Vidal | 0 | 48 | 0 | 202 |
