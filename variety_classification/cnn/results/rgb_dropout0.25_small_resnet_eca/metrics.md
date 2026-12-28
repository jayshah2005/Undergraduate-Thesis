# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.891 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.934 ± 0.026 | 0.913 ± 0.013 |
| small ResNet + ECA, mean pool | Cab Franc | 0.894 ± 0.017 | 0.875 ± 0.023 |
| small ResNet + ECA, mean pool | Chardonnay | 0.966 ± 0.016 | 0.910 ± 0.037 |
| small ResNet + ECA, mean pool | Vidal | 0.769 ± 0.061 | 0.861 ± 0.024 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 231.6 | 0.8 | 4.8 | 10.8 |
| small ResNet + ECA, mean pool | Cab Franc | 4.4 | 223.4 | 6.8 | 15.4 |
| small ResNet + ECA, mean pool | Chardonnay | 3.8 | 0.0 | 241.6 | 4.6 |
| small ResNet + ECA, mean pool | Vidal | 14.0 | 31.2 | 12.6 | 192.2 |
