# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, attention pool | 0.909 [0.900, 0.918] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.960 | 0.983 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.868 | 0.851 |
| small ResNet + CBAM, attention pool | Chardonnay | 1.000 | 0.951 |
| small ResNet + CBAM, attention pool | Vidal | 0.808 | 0.849 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 238 | 0 | 3 | 7 |
| small ResNet + CBAM, attention pool | Cab Franc | 0 | 217 | 4 | 29 |
| small ResNet + CBAM, attention pool | Chardonnay | 0 | 0 | 250 | 0 |
| small ResNet + CBAM, attention pool | Vidal | 4 | 38 | 6 | 202 |
