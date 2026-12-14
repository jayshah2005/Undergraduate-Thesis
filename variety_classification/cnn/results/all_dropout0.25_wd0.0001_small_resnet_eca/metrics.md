# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.909 [0.897, 0.921] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.988 | 1.000 |
| small ResNet + ECA, mean pool | Cab Franc | 0.872 | 0.835 |
| small ResNet + ECA, mean pool | Chardonnay | 0.948 | 0.996 |
| small ResNet + ECA, mean pool | Vidal | 0.828 | 0.815 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 245 | 0 | 0 | 3 |
| small ResNet + ECA, mean pool | Cab Franc | 0 | 218 | 1 | 31 |
| small ResNet + ECA, mean pool | Chardonnay | 0 | 0 | 237 | 13 |
| small ResNet + ECA, mean pool | Vidal | 0 | 43 | 0 | 207 |
