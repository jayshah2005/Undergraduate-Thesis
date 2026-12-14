# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.895 [0.882, 0.906] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.968 | 1.000 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.812 | 0.806 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.996 | 0.988 |
| small ResNet + CBAM, mean pool | Vidal | 0.804 | 0.791 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 240 | 0 | 1 | 7 |
| small ResNet + CBAM, mean pool | Cab Franc | 0 | 203 | 2 | 45 |
| small ResNet + CBAM, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| small ResNet + CBAM, mean pool | Vidal | 0 | 49 | 0 | 201 |
