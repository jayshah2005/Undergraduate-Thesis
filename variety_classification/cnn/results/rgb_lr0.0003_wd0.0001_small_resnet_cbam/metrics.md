# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.896 ± 0.014 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.906 ± 0.019 | 0.949 ± 0.014 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.884 ± 0.026 | 0.889 ± 0.027 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.978 ± 0.015 | 0.880 ± 0.018 |
| small ResNet + CBAM, mean pool | Vidal | 0.818 ± 0.051 | 0.871 ± 0.036 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 224.6 | 0.4 | 11.8 | 11.2 |
| small ResNet + CBAM, mean pool | Cab Franc | 5.8 | 221.0 | 7.4 | 15.8 |
| small ResNet + CBAM, mean pool | Chardonnay | 2.4 | 0.0 | 244.4 | 3.2 |
| small ResNet + CBAM, mean pool | Vidal | 4.0 | 27.2 | 14.4 | 204.4 |
