# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, attention pool | 0.901 [0.889, 0.912] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.960 | 0.952 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.856 | 0.856 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.980 | 0.992 |
| small ResNet + CBAM, attention pool | Vidal | 0.808 | 0.805 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 238 | 0 | 0 | 10 |
| small ResNet + CBAM, attention pool | Cab Franc | 0 | 214 | 2 | 34 |
| small ResNet + CBAM, attention pool | Chardonnay | 0 | 0 | 245 | 5 |
| small ResNet + CBAM, attention pool | Vidal | 12 | 36 | 0 | 202 |
