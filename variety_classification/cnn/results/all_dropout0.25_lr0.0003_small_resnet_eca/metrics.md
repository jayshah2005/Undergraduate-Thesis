# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.909 [0.899, 0.919] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.988 | 0.992 |
| small ResNet + ECA, mean pool | Cab Franc | 0.832 | 0.839 |
| small ResNet + ECA, mean pool | Chardonnay | 0.992 | 0.976 |
| small ResNet + ECA, mean pool | Vidal | 0.824 | 0.827 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 245 | 0 | 0 | 3 |
| small ResNet + ECA, mean pool | Cab Franc | 0 | 208 | 4 | 38 |
| small ResNet + ECA, mean pool | Chardonnay | 0 | 0 | 248 | 2 |
| small ResNet + ECA, mean pool | Vidal | 2 | 40 | 2 | 206 |
