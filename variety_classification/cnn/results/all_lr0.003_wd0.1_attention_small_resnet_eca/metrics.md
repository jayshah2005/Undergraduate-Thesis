# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, attention pool | 0.894 [0.881, 0.906] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.952 | 1.000 |
| small ResNet + ECA, attention pool | Cab Franc | 0.860 | 0.788 |
| small ResNet + ECA, attention pool | Chardonnay | 0.992 | 0.984 |
| small ResNet + ECA, attention pool | Vidal | 0.772 | 0.814 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 236 | 0 | 1 | 11 |
| small ResNet + ECA, attention pool | Cab Franc | 0 | 215 | 3 | 32 |
| small ResNet + ECA, attention pool | Chardonnay | 0 | 1 | 248 | 1 |
| small ResNet + ECA, attention pool | Vidal | 0 | 57 | 0 | 193 |
