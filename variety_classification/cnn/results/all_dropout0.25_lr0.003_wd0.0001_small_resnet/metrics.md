# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.878 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.904 ± 0.109 | 0.958 ± 0.029 |
| small ResNet, mean pool | Cab Franc | 0.839 ± 0.055 | 0.866 ± 0.094 |
| small ResNet, mean pool | Chardonnay | 0.925 ± 0.069 | 0.957 ± 0.028 |
| small ResNet, mean pool | Vidal | 0.843 ± 0.094 | 0.774 ± 0.088 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 224.2 | 0.0 | 5.2 | 18.6 |
| small ResNet, mean pool | Cab Franc | 0.2 | 209.8 | 3.0 | 37.0 |
| small ResNet, mean pool | Chardonnay | 0.6 | 8.6 | 231.2 | 9.6 |
| small ResNet, mean pool | Vidal | 9.4 | 27.2 | 2.6 | 210.8 |
