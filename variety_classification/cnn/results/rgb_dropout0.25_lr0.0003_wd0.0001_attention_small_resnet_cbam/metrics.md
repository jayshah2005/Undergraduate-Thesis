# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.901 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.916 ± 0.054 | 0.956 ± 0.016 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.885 ± 0.019 | 0.887 ± 0.021 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.979 ± 0.007 | 0.894 ± 0.051 |
| small ResNet + CBAM, attention pool | Vidal | 0.825 ± 0.029 | 0.873 ± 0.016 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 227.2 | 0.8 | 10.4 | 9.6 |
| small ResNet + CBAM, attention pool | Cab Franc | 4.0 | 221.2 | 8.6 | 16.2 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.6 | 0.4 | 244.8 | 4.2 |
| small ResNet + CBAM, attention pool | Vidal | 6.0 | 27.2 | 10.6 | 206.2 |
