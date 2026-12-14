# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.907 [0.896, 0.917] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.980 | 0.988 |
| small ResNet + ECA, mean pool | Cab Franc | 0.840 | 0.837 |
| small ResNet + ECA, mean pool | Chardonnay | 0.992 | 0.976 |
| small ResNet + ECA, mean pool | Vidal | 0.816 | 0.826 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 243 | 0 | 0 | 5 |
| small ResNet + ECA, mean pool | Cab Franc | 0 | 210 | 4 | 36 |
| small ResNet + ECA, mean pool | Chardonnay | 0 | 0 | 248 | 2 |
| small ResNet + ECA, mean pool | Vidal | 3 | 41 | 2 | 204 |
