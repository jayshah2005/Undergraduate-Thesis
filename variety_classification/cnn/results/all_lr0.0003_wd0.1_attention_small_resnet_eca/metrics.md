# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, attention pool | 0.921 [0.911, 0.931] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.956 | 0.979 |
| small ResNet + ECA, attention pool | Cab Franc | 0.948 | 0.835 |
| small ResNet + ECA, attention pool | Chardonnay | 0.988 | 0.972 |
| small ResNet + ECA, attention pool | Vidal | 0.792 | 0.908 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 237 | 0 | 5 | 6 |
| small ResNet + ECA, attention pool | Cab Franc | 0 | 237 | 2 | 11 |
| small ResNet + ECA, attention pool | Chardonnay | 0 | 0 | 247 | 3 |
| small ResNet + ECA, attention pool | Vidal | 5 | 47 | 0 | 198 |
