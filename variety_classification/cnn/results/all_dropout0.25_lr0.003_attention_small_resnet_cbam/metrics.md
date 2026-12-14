# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, attention pool | 0.911 [0.900, 0.921] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.960 | 0.964 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.892 | 0.845 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.992 | 0.992 |
| small ResNet + CBAM, attention pool | Vidal | 0.800 | 0.844 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 238 | 0 | 1 | 9 |
| small ResNet + CBAM, attention pool | Cab Franc | 0 | 223 | 1 | 26 |
| small ResNet + CBAM, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| small ResNet + CBAM, attention pool | Vidal | 9 | 41 | 0 | 200 |
