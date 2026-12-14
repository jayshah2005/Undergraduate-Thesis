# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, attention pool | 0.909 [0.899, 0.919] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.988 | 0.992 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.864 | 0.828 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.976 | 0.980 |
| small ResNet + CBAM, attention pool | Vidal | 0.808 | 0.838 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 245 | 0 | 2 | 1 |
| small ResNet + CBAM, attention pool | Cab Franc | 0 | 216 | 2 | 32 |
| small ResNet + CBAM, attention pool | Chardonnay | 0 | 0 | 244 | 6 |
| small ResNet + CBAM, attention pool | Vidal | 2 | 45 | 1 | 202 |
