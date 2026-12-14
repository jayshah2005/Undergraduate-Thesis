# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.917 [0.906, 0.927] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.988 | 0.965 |
| small ResNet + ECA, mean pool | Cab Franc | 0.860 | 0.870 |
| small ResNet + ECA, mean pool | Chardonnay | 0.988 | 0.984 |
| small ResNet + ECA, mean pool | Vidal | 0.832 | 0.846 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 245 | 0 | 2 | 1 |
| small ResNet + ECA, mean pool | Cab Franc | 0 | 215 | 1 | 34 |
| small ResNet + ECA, mean pool | Chardonnay | 0 | 0 | 247 | 3 |
| small ResNet + ECA, mean pool | Vidal | 9 | 32 | 1 | 208 |
