# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| small ResNet, mean pool | 0.903 [0.891, 0.915] |

| model | variety | recall | precision |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.976 | 0.945 |
| small ResNet, mean pool | Cab Franc | 0.852 | 0.866 |
| small ResNet, mean pool | Chardonnay | 0.976 | 0.980 |
| small ResNet, mean pool | Vidal | 0.808 | 0.818 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 242 | 0 | 3 | 3 |
| small ResNet, mean pool | Cab Franc | 0 | 213 | 1 | 36 |
| small ResNet, mean pool | Chardonnay | 0 | 0 | 244 | 6 |
| small ResNet, mean pool | Vidal | 14 | 33 | 1 | 202 |
