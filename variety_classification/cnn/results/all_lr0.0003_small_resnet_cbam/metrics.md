# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.909 [0.900, 0.919] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.988 | 1.000 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.836 | 0.820 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.996 | 0.969 |
| small ResNet + CBAM, mean pool | Vidal | 0.816 | 0.846 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 245 | 0 | 3 | 0 |
| small ResNet + CBAM, mean pool | Cab Franc | 0 | 209 | 5 | 36 |
| small ResNet + CBAM, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| small ResNet + CBAM, mean pool | Vidal | 0 | 46 | 0 | 204 |
