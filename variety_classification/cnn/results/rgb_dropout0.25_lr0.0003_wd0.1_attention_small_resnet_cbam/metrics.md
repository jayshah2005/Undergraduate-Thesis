# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.908 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.940 ± 0.019 | 0.950 ± 0.021 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.879 ± 0.035 | 0.902 ± 0.019 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.977 ± 0.009 | 0.902 ± 0.024 |
| small ResNet + CBAM, attention pool | Vidal | 0.835 ± 0.019 | 0.877 ± 0.015 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 233.2 | 1.2 | 6.6 | 7.0 |
| small ResNet + CBAM, attention pool | Cab Franc | 2.2 | 219.8 | 9.6 | 18.4 |
| small ResNet + CBAM, attention pool | Chardonnay | 1.8 | 0.2 | 244.2 | 3.8 |
| small ResNet + CBAM, attention pool | Vidal | 8.4 | 22.4 | 10.4 | 208.8 |
