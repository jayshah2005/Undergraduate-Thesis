# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.905 [0.895, 0.915] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 1.000 | 1.000 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.832 | 0.809 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.984 | 0.996 |
| small ResNet + CBAM, mean pool | Vidal | 0.804 | 0.817 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 248 | 0 | 0 | 0 |
| small ResNet + CBAM, mean pool | Cab Franc | 0 | 208 | 1 | 41 |
| small ResNet + CBAM, mean pool | Chardonnay | 0 | 0 | 246 | 4 |
| small ResNet + CBAM, mean pool | Vidal | 0 | 49 | 0 | 201 |
