# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.887 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.889 ± 0.052 | 0.928 ± 0.026 |
| small ResNet + ECA, mean pool | Cab Franc | 0.885 ± 0.025 | 0.863 ± 0.035 |
| small ResNet + ECA, mean pool | Chardonnay | 0.967 ± 0.015 | 0.876 ± 0.040 |
| small ResNet + ECA, mean pool | Vidal | 0.808 ± 0.038 | 0.889 ± 0.039 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 220.4 | 6.0 | 12.8 | 8.8 |
| small ResNet + ECA, mean pool | Cab Franc | 3.8 | 221.2 | 12.6 | 12.4 |
| small ResNet + ECA, mean pool | Chardonnay | 3.6 | 0.4 | 241.8 | 4.2 |
| small ResNet + ECA, mean pool | Vidal | 9.8 | 29.0 | 9.2 | 202.0 |
