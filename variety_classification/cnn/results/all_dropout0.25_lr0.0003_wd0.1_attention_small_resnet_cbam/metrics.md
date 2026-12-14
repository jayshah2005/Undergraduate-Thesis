# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, attention pool | 0.904 [0.892, 0.915] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.972 | 0.968 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.848 | 0.845 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.984 | 0.996 |
| small ResNet + CBAM, attention pool | Vidal | 0.812 | 0.809 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 241 | 0 | 0 | 7 |
| small ResNet + CBAM, attention pool | Cab Franc | 0 | 212 | 1 | 37 |
| small ResNet + CBAM, attention pool | Chardonnay | 0 | 0 | 246 | 4 |
| small ResNet + CBAM, attention pool | Vidal | 8 | 39 | 0 | 203 |
