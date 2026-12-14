# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, attention pool | 0.891 [0.880, 0.902] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.944 | 0.979 |
| small ResNet + ECA, attention pool | Cab Franc | 0.828 | 0.821 |
| small ResNet + ECA, attention pool | Chardonnay | 0.996 | 0.992 |
| small ResNet + ECA, attention pool | Vidal | 0.796 | 0.777 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 234 | 0 | 0 | 14 |
| small ResNet + ECA, attention pool | Cab Franc | 0 | 207 | 1 | 42 |
| small ResNet + ECA, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| small ResNet + ECA, attention pool | Vidal | 5 | 45 | 1 | 199 |
