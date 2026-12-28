# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.893 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.897 ± 0.009 | 0.927 ± 0.013 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.865 ± 0.030 | 0.912 ± 0.024 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.974 ± 0.007 | 0.880 ± 0.029 |
| small ResNet + CBAM, attention pool | Vidal | 0.835 ± 0.037 | 0.856 ± 0.030 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 222.4 | 1.2 | 10.8 | 13.6 |
| small ResNet + CBAM, attention pool | Cab Franc | 5.8 | 216.2 | 10.0 | 18.0 |
| small ResNet + CBAM, attention pool | Chardonnay | 3.0 | 0.0 | 243.4 | 3.6 |
| small ResNet + CBAM, attention pool | Vidal | 8.8 | 19.8 | 12.6 | 208.8 |
