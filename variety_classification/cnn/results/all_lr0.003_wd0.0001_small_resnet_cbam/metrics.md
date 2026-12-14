# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.898 [0.888, 0.908] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 1.000 | 0.984 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.816 | 0.829 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.960 | 0.996 |
| small ResNet + CBAM, mean pool | Vidal | 0.816 | 0.788 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 248 | 0 | 0 | 0 |
| small ResNet + CBAM, mean pool | Cab Franc | 0 | 204 | 1 | 45 |
| small ResNet + CBAM, mean pool | Chardonnay | 0 | 0 | 240 | 10 |
| small ResNet + CBAM, mean pool | Vidal | 4 | 42 | 0 | 204 |
