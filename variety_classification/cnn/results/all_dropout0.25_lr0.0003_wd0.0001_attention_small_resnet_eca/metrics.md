# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, attention pool | 0.896 [0.885, 0.907] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.956 | 0.996 |
| small ResNet + ECA, attention pool | Cab Franc | 0.840 | 0.811 |
| small ResNet + ECA, attention pool | Chardonnay | 0.988 | 0.992 |
| small ResNet + ECA, attention pool | Vidal | 0.800 | 0.794 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 237 | 0 | 1 | 10 |
| small ResNet + ECA, attention pool | Cab Franc | 0 | 210 | 1 | 39 |
| small ResNet + ECA, attention pool | Chardonnay | 0 | 0 | 247 | 3 |
| small ResNet + ECA, attention pool | Vidal | 1 | 49 | 0 | 200 |
