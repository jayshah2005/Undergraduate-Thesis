# Variety CNN: small ResNet, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, mean pool | 0.891 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, mean pool | Baco | 0.972 ± 0.024 | 0.961 ± 0.038 |
| small ResNet, mean pool | Cab Franc | 0.831 ± 0.048 | 0.874 ± 0.072 |
| small ResNet, mean pool | Chardonnay | 0.925 ± 0.055 | 0.975 ± 0.025 |
| small ResNet, mean pool | Vidal | 0.835 ± 0.093 | 0.782 ± 0.071 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, mean pool | Baco | 241.0 | 0.0 | 3.2 | 3.8 |
| small ResNet, mean pool | Cab Franc | 0.6 | 207.8 | 1.2 | 40.4 |
| small ResNet, mean pool | Chardonnay | 0.4 | 1.4 | 231.2 | 17.0 |
| small ResNet, mean pool | Vidal | 9.2 | 30.2 | 1.8 | 208.8 |
