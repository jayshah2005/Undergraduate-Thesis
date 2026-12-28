# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.889 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.906 ± 0.034 | 0.919 ± 0.016 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.866 ± 0.028 | 0.887 ± 0.031 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.966 ± 0.004 | 0.882 ± 0.022 |
| small ResNet + CBAM, attention pool | Vidal | 0.818 ± 0.050 | 0.871 ± 0.030 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 224.8 | 2.2 | 11.4 | 9.6 |
| small ResNet + CBAM, attention pool | Cab Franc | 8.0 | 216.6 | 8.8 | 16.6 |
| small ResNet + CBAM, attention pool | Chardonnay | 3.6 | 0.8 | 241.4 | 4.2 |
| small ResNet + CBAM, attention pool | Vidal | 8.4 | 25.0 | 12.2 | 204.4 |
