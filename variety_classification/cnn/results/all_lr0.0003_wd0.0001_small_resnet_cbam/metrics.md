# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.903 [0.893, 0.913] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.980 | 0.984 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.832 | 0.822 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.996 | 0.961 |
| small ResNet + CBAM, mean pool | Vidal | 0.804 | 0.841 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 243 | 0 | 3 | 2 |
| small ResNet + CBAM, mean pool | Cab Franc | 0 | 208 | 7 | 35 |
| small ResNet + CBAM, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| small ResNet + CBAM, mean pool | Vidal | 4 | 45 | 0 | 201 |
