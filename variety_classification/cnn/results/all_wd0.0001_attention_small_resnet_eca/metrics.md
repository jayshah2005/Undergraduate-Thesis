# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + ECA, attention pool | 0.917 [0.907, 0.927] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.988 | 1.000 |
| small ResNet + ECA, attention pool | Cab Franc | 0.884 | 0.822 |
| small ResNet + ECA, attention pool | Chardonnay | 0.988 | 1.000 |
| small ResNet + ECA, attention pool | Vidal | 0.808 | 0.852 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 245 | 0 | 0 | 3 |
| small ResNet + ECA, attention pool | Cab Franc | 0 | 221 | 0 | 29 |
| small ResNet + ECA, attention pool | Chardonnay | 0 | 0 | 247 | 3 |
| small ResNet + ECA, attention pool | Vidal | 0 | 48 | 0 | 202 |
