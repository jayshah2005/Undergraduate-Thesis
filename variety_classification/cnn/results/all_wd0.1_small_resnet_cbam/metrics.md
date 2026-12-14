# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.902 [0.891, 0.913] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.980 | 0.931 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.848 | 0.876 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.972 | 0.992 |
| small ResNet + CBAM, mean pool | Vidal | 0.808 | 0.808 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 243 | 0 | 0 | 5 |
| small ResNet + CBAM, mean pool | Cab Franc | 0 | 212 | 2 | 36 |
| small ResNet + CBAM, mean pool | Chardonnay | 0 | 0 | 243 | 7 |
| small ResNet + CBAM, mean pool | Vidal | 18 | 30 | 0 | 202 |
