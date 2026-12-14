# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.903 [0.895, 0.912] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.996 | 0.901 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.820 | 0.903 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.996 | 0.973 |
| small ResNet + CBAM, mean pool | Vidal | 0.800 | 0.830 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 247 | 0 | 0 | 1 |
| small ResNet + CBAM, mean pool | Cab Franc | 0 | 205 | 6 | 39 |
| small ResNet + CBAM, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| small ResNet + CBAM, mean pool | Vidal | 27 | 22 | 1 | 200 |
