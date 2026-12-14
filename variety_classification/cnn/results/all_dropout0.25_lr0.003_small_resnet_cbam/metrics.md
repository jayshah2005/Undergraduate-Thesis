# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.901 [0.890, 0.912] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.956 | 0.963 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.856 | 0.839 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.992 | 0.969 |
| small ResNet + CBAM, mean pool | Vidal | 0.800 | 0.830 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 237 | 0 | 5 | 6 |
| small ResNet + CBAM, mean pool | Cab Franc | 0 | 214 | 3 | 33 |
| small ResNet + CBAM, mean pool | Chardonnay | 0 | 0 | 248 | 2 |
| small ResNet + CBAM, mean pool | Vidal | 9 | 41 | 0 | 200 |
