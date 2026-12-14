# Variety CNN: small ResNet + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, mean pool | 0.899 [0.889, 0.909] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.992 | 0.969 |
| small ResNet + ECA, mean pool | Cab Franc | 0.808 | 0.831 |
| small ResNet + ECA, mean pool | Chardonnay | 0.992 | 0.973 |
| small ResNet + ECA, mean pool | Vidal | 0.804 | 0.817 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 246 | 0 | 1 | 1 |
| small ResNet + ECA, mean pool | Cab Franc | 0 | 202 | 6 | 42 |
| small ResNet + ECA, mean pool | Chardonnay | 0 | 0 | 248 | 2 |
| small ResNet + ECA, mean pool | Vidal | 8 | 41 | 0 | 201 |
