# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet + CBAM, mean pool | 0.912 [0.902, 0.922] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.984 | 1.000 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.864 | 0.815 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.996 | 0.984 |
| small ResNet + CBAM, mean pool | Vidal | 0.804 | 0.852 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 244 | 0 | 1 | 3 |
| small ResNet + CBAM, mean pool | Cab Franc | 0 | 216 | 3 | 31 |
| small ResNet + CBAM, mean pool | Chardonnay | 0 | 0 | 249 | 1 |
| small ResNet + CBAM, mean pool | Vidal | 0 | 49 | 0 | 201 |
