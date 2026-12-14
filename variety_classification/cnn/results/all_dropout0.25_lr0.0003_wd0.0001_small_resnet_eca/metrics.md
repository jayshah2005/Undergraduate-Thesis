# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.912 [0.901, 0.922] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.972 | 0.992 |
| small ResNet + ECA, mean pool | Cab Franc | 0.856 | 0.839 |
| small ResNet + ECA, mean pool | Chardonnay | 1.000 | 0.973 |
| small ResNet + ECA, mean pool | Vidal | 0.820 | 0.844 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 241 | 0 | 3 | 4 |
| small ResNet + ECA, mean pool | Cab Franc | 0 | 214 | 2 | 34 |
| small ResNet + ECA, mean pool | Chardonnay | 0 | 0 | 250 | 0 |
| small ResNet + ECA, mean pool | Vidal | 2 | 41 | 2 | 205 |
