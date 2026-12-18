# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.897 ± 0.022 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.944 ± 0.036 | 0.979 ± 0.015 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.863 ± 0.054 | 0.824 ± 0.090 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.978 ± 0.017 | 0.956 ± 0.033 |
| small ResNet + CBAM, mean pool | Vidal | 0.802 ± 0.106 | 0.848 ± 0.060 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 234.0 | 4.6 | 3.6 | 5.8 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.8 | 215.8 | 5.2 | 28.2 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.2 | 1.6 | 244.6 | 3.6 |
| small ResNet + CBAM, mean pool | Vidal | 4.0 | 42.8 | 2.8 | 200.4 |
