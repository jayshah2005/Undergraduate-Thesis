# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.902 [0.891, 0.912] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.980 | 0.992 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.848 | 0.819 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.976 | 0.984 |
| small ResNet + CBAM, mean pool | Vidal | 0.804 | 0.817 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 243 | 0 | 3 | 2 |
| small ResNet + CBAM, mean pool | Cab Franc | 0 | 212 | 1 | 37 |
| small ResNet + CBAM, mean pool | Chardonnay | 0 | 0 | 244 | 6 |
| small ResNet + CBAM, mean pool | Vidal | 2 | 47 | 0 | 201 |
