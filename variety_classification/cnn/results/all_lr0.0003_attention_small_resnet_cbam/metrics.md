# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, attention pool | 0.908 [0.897, 0.918] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.980 | 0.972 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.868 | 0.831 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.988 | 0.988 |
| small ResNet + CBAM, attention pool | Vidal | 0.796 | 0.840 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 243 | 0 | 1 | 4 |
| small ResNet + CBAM, attention pool | Cab Franc | 0 | 217 | 2 | 31 |
| small ResNet + CBAM, attention pool | Chardonnay | 0 | 0 | 247 | 3 |
| small ResNet + CBAM, attention pool | Vidal | 7 | 44 | 0 | 199 |
