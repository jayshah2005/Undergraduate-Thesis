# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, attention pool | 0.915 [0.905, 0.924] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.984 | 0.968 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.872 | 0.845 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.996 | 0.996 |
| small ResNet + CBAM, attention pool | Vidal | 0.808 | 0.849 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 244 | 0 | 0 | 4 |
| small ResNet + CBAM, attention pool | Cab Franc | 0 | 218 | 1 | 31 |
| small ResNet + CBAM, attention pool | Chardonnay | 0 | 0 | 249 | 1 |
| small ResNet + CBAM, attention pool | Vidal | 8 | 40 | 0 | 202 |
