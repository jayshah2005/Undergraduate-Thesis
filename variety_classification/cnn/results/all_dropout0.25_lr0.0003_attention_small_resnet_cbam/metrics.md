# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, attention pool | 0.904 [0.893, 0.914] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.972 | 0.980 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.864 | 0.834 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.972 | 0.984 |
| small ResNet + CBAM, attention pool | Vidal | 0.808 | 0.821 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 241 | 0 | 3 | 4 |
| small ResNet + CBAM, attention pool | Cab Franc | 0 | 216 | 1 | 33 |
| small ResNet + CBAM, attention pool | Chardonnay | 0 | 0 | 243 | 7 |
| small ResNet + CBAM, attention pool | Vidal | 5 | 43 | 0 | 202 |
