# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.901 [0.889, 0.912] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.992 | 0.988 |
| small ResNet + ECA, mean pool | Cab Franc | 0.828 | 0.821 |
| small ResNet + ECA, mean pool | Chardonnay | 0.976 | 0.996 |
| small ResNet + ECA, mean pool | Vidal | 0.808 | 0.802 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 246 | 0 | 0 | 2 |
| small ResNet + ECA, mean pool | Cab Franc | 0 | 207 | 1 | 42 |
| small ResNet + ECA, mean pool | Chardonnay | 0 | 0 | 244 | 6 |
| small ResNet + ECA, mean pool | Vidal | 3 | 45 | 0 | 202 |
