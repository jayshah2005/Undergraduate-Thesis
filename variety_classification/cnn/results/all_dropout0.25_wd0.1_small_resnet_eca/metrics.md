# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.910 [0.900, 0.920] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.988 | 1.000 |
| small ResNet + ECA, mean pool | Cab Franc | 0.860 | 0.814 |
| small ResNet + ECA, mean pool | Chardonnay | 0.988 | 0.992 |
| small ResNet + ECA, mean pool | Vidal | 0.804 | 0.838 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 245 | 0 | 0 | 3 |
| small ResNet + ECA, mean pool | Cab Franc | 0 | 215 | 2 | 33 |
| small ResNet + ECA, mean pool | Chardonnay | 0 | 0 | 247 | 3 |
| small ResNet + ECA, mean pool | Vidal | 0 | 49 | 0 | 201 |
