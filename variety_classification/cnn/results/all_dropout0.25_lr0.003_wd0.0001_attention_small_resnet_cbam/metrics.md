# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, attention pool | 0.890 [0.878, 0.901] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.968 | 0.996 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.816 | 0.800 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.984 | 0.992 |
| small ResNet + CBAM, attention pool | Vidal | 0.792 | 0.780 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 240 | 0 | 1 | 7 |
| small ResNet + CBAM, attention pool | Cab Franc | 0 | 204 | 1 | 45 |
| small ResNet + CBAM, attention pool | Chardonnay | 0 | 0 | 246 | 4 |
| small ResNet + CBAM, attention pool | Vidal | 1 | 51 | 0 | 198 |
