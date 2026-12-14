# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.902 [0.890, 0.914] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.992 | 1.000 |
| small ResNet + ECA, mean pool | Cab Franc | 0.844 | 0.837 |
| small ResNet + ECA, mean pool | Chardonnay | 0.936 | 0.996 |
| small ResNet + ECA, mean pool | Vidal | 0.836 | 0.789 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 246 | 0 | 0 | 2 |
| small ResNet + ECA, mean pool | Cab Franc | 0 | 211 | 1 | 38 |
| small ResNet + ECA, mean pool | Chardonnay | 0 | 0 | 234 | 16 |
| small ResNet + ECA, mean pool | Vidal | 0 | 41 | 0 | 209 |
