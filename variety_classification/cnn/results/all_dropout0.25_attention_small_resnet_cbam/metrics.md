# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, attention pool | 0.913 [0.903, 0.923] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.976 | 1.000 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.884 | 0.825 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.980 | 0.996 |
| small ResNet + CBAM, attention pool | Vidal | 0.812 | 0.839 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 242 | 0 | 0 | 6 |
| small ResNet + CBAM, attention pool | Cab Franc | 0 | 221 | 1 | 28 |
| small ResNet + CBAM, attention pool | Chardonnay | 0 | 0 | 245 | 5 |
| small ResNet + CBAM, attention pool | Vidal | 0 | 47 | 0 | 203 |
