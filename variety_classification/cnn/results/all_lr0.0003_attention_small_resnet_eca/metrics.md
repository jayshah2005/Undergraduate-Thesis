# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, attention pool | 0.920 [0.910, 0.930] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.940 | 0.991 |
| small ResNet + ECA, attention pool | Cab Franc | 0.952 | 0.832 |
| small ResNet + ECA, attention pool | Chardonnay | 0.988 | 0.969 |
| small ResNet + ECA, attention pool | Vidal | 0.800 | 0.901 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 233 | 0 | 6 | 9 |
| small ResNet + ECA, attention pool | Cab Franc | 0 | 238 | 2 | 10 |
| small ResNet + ECA, attention pool | Chardonnay | 0 | 0 | 247 | 3 |
| small ResNet + ECA, attention pool | Vidal | 2 | 48 | 0 | 200 |
