# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, attention pool | 0.897 [0.886, 0.908] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.964 | 0.976 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.844 | 0.831 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.976 | 0.984 |
| small ResNet + CBAM, attention pool | Vidal | 0.804 | 0.801 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 239 | 0 | 2 | 7 |
| small ResNet + CBAM, attention pool | Cab Franc | 0 | 211 | 2 | 37 |
| small ResNet + CBAM, attention pool | Chardonnay | 0 | 0 | 244 | 6 |
| small ResNet + CBAM, attention pool | Vidal | 6 | 43 | 0 | 201 |
