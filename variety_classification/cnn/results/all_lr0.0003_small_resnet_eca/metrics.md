# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.902 [0.892, 0.912] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.980 | 0.980 |
| small ResNet + ECA, mean pool | Cab Franc | 0.840 | 0.824 |
| small ResNet + ECA, mean pool | Chardonnay | 0.996 | 0.961 |
| small ResNet + ECA, mean pool | Vidal | 0.792 | 0.839 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 243 | 0 | 2 | 3 |
| small ResNet + ECA, mean pool | Cab Franc | 0 | 210 | 6 | 34 |
| small ResNet + ECA, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| small ResNet + ECA, mean pool | Vidal | 5 | 45 | 2 | 198 |
