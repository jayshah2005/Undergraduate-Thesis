# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.899 [0.889, 0.909] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.988 | 0.961 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.836 | 0.833 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.984 | 0.980 |
| small ResNet + CBAM, mean pool | Vidal | 0.788 | 0.817 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 245 | 0 | 3 | 0 |
| small ResNet + CBAM, mean pool | Cab Franc | 0 | 209 | 1 | 40 |
| small ResNet + CBAM, mean pool | Chardonnay | 0 | 0 | 246 | 4 |
| small ResNet + CBAM, mean pool | Vidal | 10 | 42 | 1 | 197 |
