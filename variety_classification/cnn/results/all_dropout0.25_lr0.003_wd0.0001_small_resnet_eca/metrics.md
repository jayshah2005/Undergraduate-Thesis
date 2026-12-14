# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.903 [0.891, 0.915] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.992 | 0.996 |
| small ResNet + ECA, mean pool | Cab Franc | 0.840 | 0.850 |
| small ResNet + ECA, mean pool | Chardonnay | 0.932 | 0.991 |
| small ResNet + ECA, mean pool | Vidal | 0.848 | 0.788 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 246 | 0 | 0 | 2 |
| small ResNet + ECA, mean pool | Cab Franc | 0 | 210 | 2 | 38 |
| small ResNet + ECA, mean pool | Chardonnay | 0 | 0 | 233 | 17 |
| small ResNet + ECA, mean pool | Vidal | 1 | 37 | 0 | 212 |
