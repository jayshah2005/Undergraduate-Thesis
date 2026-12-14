# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.899 [0.888, 0.910] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 1.000 | 0.969 |
| small ResNet + ECA, mean pool | Cab Franc | 0.848 | 0.841 |
| small ResNet + ECA, mean pool | Chardonnay | 0.940 | 0.996 |
| small ResNet + ECA, mean pool | Vidal | 0.808 | 0.795 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 248 | 0 | 0 | 0 |
| small ResNet + ECA, mean pool | Cab Franc | 0 | 212 | 1 | 37 |
| small ResNet + ECA, mean pool | Chardonnay | 0 | 0 | 235 | 15 |
| small ResNet + ECA, mean pool | Vidal | 8 | 40 | 0 | 202 |
