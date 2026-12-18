# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.888 ± 0.014 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.970 ± 0.041 | 0.894 ± 0.078 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.799 ± 0.044 | 0.913 ± 0.048 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.968 ± 0.045 | 0.946 ± 0.061 |
| small ResNet + CBAM, mean pool | Vidal | 0.814 ± 0.038 | 0.820 ± 0.096 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 240.6 | 0.0 | 1.8 | 5.6 |
| small ResNet + CBAM, mean pool | Cab Franc | 5.0 | 199.8 | 10.4 | 34.8 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.4 | 0.0 | 242.0 | 7.6 |
| small ResNet + CBAM, mean pool | Vidal | 24.0 | 19.6 | 2.8 | 203.6 |
