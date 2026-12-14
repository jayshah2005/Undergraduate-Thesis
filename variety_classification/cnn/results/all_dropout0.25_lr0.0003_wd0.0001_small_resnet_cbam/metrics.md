# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.919 [0.910, 0.928] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.992 | 0.992 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.884 | 0.828 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.992 | 0.988 |
| small ResNet + CBAM, mean pool | Vidal | 0.808 | 0.871 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 246 | 0 | 2 | 0 |
| small ResNet + CBAM, mean pool | Cab Franc | 0 | 221 | 1 | 28 |
| small ResNet + CBAM, mean pool | Chardonnay | 0 | 0 | 248 | 2 |
| small ResNet + CBAM, mean pool | Vidal | 2 | 46 | 0 | 202 |
