# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.910 [0.900, 0.921] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.996 | 0.976 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.832 | 0.846 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.988 | 0.996 |
| small ResNet + CBAM, mean pool | Vidal | 0.824 | 0.821 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 247 | 0 | 0 | 1 |
| small ResNet + CBAM, mean pool | Cab Franc | 0 | 208 | 1 | 41 |
| small ResNet + CBAM, mean pool | Chardonnay | 0 | 0 | 247 | 3 |
| small ResNet + CBAM, mean pool | Vidal | 6 | 38 | 0 | 206 |
