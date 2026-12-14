# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, attention pool | 0.923 [0.913, 0.932] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.968 | 0.923 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.940 | 0.864 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.988 | 0.980 |
| small ResNet + CBAM, attention pool | Vidal | 0.796 | 0.930 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 240 | 0 | 4 | 4 |
| small ResNet + CBAM, attention pool | Cab Franc | 5 | 235 | 1 | 9 |
| small ResNet + CBAM, attention pool | Chardonnay | 0 | 1 | 247 | 2 |
| small ResNet + CBAM, attention pool | Vidal | 15 | 36 | 0 | 199 |
