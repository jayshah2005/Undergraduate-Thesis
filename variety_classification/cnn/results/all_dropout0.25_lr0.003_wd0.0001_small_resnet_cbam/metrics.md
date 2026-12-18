# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.879 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.927 ± 0.049 | 0.949 ± 0.052 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.816 ± 0.063 | 0.861 ± 0.059 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.956 ± 0.020 | 0.974 ± 0.026 |
| small ResNet + CBAM, mean pool | Vidal | 0.818 ± 0.028 | 0.755 ± 0.036 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 230.0 | 0.4 | 3.2 | 14.4 |
| small ResNet + CBAM, mean pool | Cab Franc | 1.0 | 204.0 | 2.8 | 42.2 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.0 | 0.4 | 239.0 | 10.6 |
| small ResNet + CBAM, mean pool | Vidal | 11.6 | 33.4 | 0.4 | 204.6 |
