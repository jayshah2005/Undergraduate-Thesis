# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, attention pool | 0.914 [0.903, 0.924] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.992 | 0.965 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.876 | 0.852 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.976 | 0.992 |
| small ResNet + CBAM, attention pool | Vidal | 0.812 | 0.846 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 246 | 0 | 1 | 1 |
| small ResNet + CBAM, attention pool | Cab Franc | 0 | 219 | 1 | 30 |
| small ResNet + CBAM, attention pool | Chardonnay | 0 | 0 | 244 | 6 |
| small ResNet + CBAM, attention pool | Vidal | 9 | 38 | 0 | 203 |
