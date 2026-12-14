# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, attention pool | 0.913 [0.902, 0.923] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.968 | 0.996 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.892 | 0.826 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.992 | 0.984 |
| small ResNet + CBAM, attention pool | Vidal | 0.800 | 0.851 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 240 | 0 | 0 | 8 |
| small ResNet + CBAM, attention pool | Cab Franc | 0 | 223 | 2 | 25 |
| small ResNet + CBAM, attention pool | Chardonnay | 0 | 0 | 248 | 2 |
| small ResNet + CBAM, attention pool | Vidal | 1 | 47 | 2 | 200 |
