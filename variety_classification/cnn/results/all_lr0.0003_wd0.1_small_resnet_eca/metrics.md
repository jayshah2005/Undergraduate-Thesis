# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.908 [0.899, 0.917] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.988 | 1.000 |
| small ResNet + ECA, mean pool | Cab Franc | 0.844 | 0.812 |
| small ResNet + ECA, mean pool | Chardonnay | 0.996 | 0.976 |
| small ResNet + ECA, mean pool | Vidal | 0.804 | 0.845 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 245 | 0 | 2 | 1 |
| small ResNet + ECA, mean pool | Cab Franc | 0 | 211 | 4 | 35 |
| small ResNet + ECA, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| small ResNet + ECA, mean pool | Vidal | 0 | 49 | 0 | 201 |
