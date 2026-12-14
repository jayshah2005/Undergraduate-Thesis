# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.901 [0.888, 0.913] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.976 | 0.980 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.824 | 0.851 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.968 | 0.996 |
| small ResNet + CBAM, mean pool | Vidal | 0.836 | 0.786 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 242 | 0 | 0 | 6 |
| small ResNet + CBAM, mean pool | Cab Franc | 0 | 206 | 1 | 43 |
| small ResNet + CBAM, mean pool | Chardonnay | 0 | 0 | 242 | 8 |
| small ResNet + CBAM, mean pool | Vidal | 5 | 36 | 0 | 209 |
