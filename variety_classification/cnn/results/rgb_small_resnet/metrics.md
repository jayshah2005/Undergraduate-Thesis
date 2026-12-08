# Variety CNN: small ResNet, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, mean pool | 0.912 [0.895, 0.927] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.964 | 0.926 |
| small ResNet, mean pool | Cab Franc | 0.896 | 0.900 |
| small ResNet, mean pool | Chardonnay | 0.960 | 0.923 |
| small ResNet, mean pool | Vidal | 0.828 | 0.896 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 239 | 0 | 5 | 4 |
| small ResNet, mean pool | Cab Franc | 5 | 224 | 7 | 14 |
| small ResNet, mean pool | Chardonnay | 4 | 0 | 240 | 6 |
| small ResNet, mean pool | Vidal | 10 | 25 | 8 | 207 |
