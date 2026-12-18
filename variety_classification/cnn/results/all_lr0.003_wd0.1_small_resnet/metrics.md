# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.859 ± 0.050 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.898 ± 0.079 | 0.936 ± 0.093 |
| small ResNet, mean pool | Cab Franc | 0.763 ± 0.087 | 0.899 ± 0.086 |
| small ResNet, mean pool | Chardonnay | 0.942 ± 0.033 | 0.898 ± 0.117 |
| small ResNet, mean pool | Vidal | 0.832 ± 0.083 | 0.755 ± 0.085 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 222.8 | 0.0 | 15.6 | 9.6 |
| small ResNet, mean pool | Cab Franc | 3.8 | 190.8 | 6.8 | 48.6 |
| small ResNet, mean pool | Chardonnay | 1.8 | 1.8 | 235.4 | 11.0 |
| small ResNet, mean pool | Vidal | 12.4 | 20.2 | 9.4 | 208.0 |
