# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.910 [0.900, 0.919] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.980 | 1.000 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.860 | 0.814 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.996 | 0.980 |
| small ResNet + CBAM, mean pool | Vidal | 0.804 | 0.848 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 243 | 0 | 3 | 2 |
| small ResNet + CBAM, mean pool | Cab Franc | 0 | 215 | 2 | 33 |
| small ResNet + CBAM, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| small ResNet + CBAM, mean pool | Vidal | 0 | 49 | 0 | 201 |
