# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.908 [0.896, 0.920] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.996 | 1.000 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.836 | 0.839 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.960 | 0.976 |
| small ResNet + CBAM, mean pool | Vidal | 0.840 | 0.820 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 247 | 0 | 1 | 0 |
| small ResNet + CBAM, mean pool | Cab Franc | 0 | 209 | 5 | 36 |
| small ResNet + CBAM, mean pool | Chardonnay | 0 | 0 | 240 | 10 |
| small ResNet + CBAM, mean pool | Vidal | 0 | 40 | 0 | 210 |
