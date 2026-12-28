# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.880 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.903 ± 0.059 | 0.914 ± 0.024 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.833 ± 0.038 | 0.886 ± 0.029 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.968 ± 0.009 | 0.876 ± 0.017 |
| small ResNet + CBAM, attention pool | Vidal | 0.816 ± 0.059 | 0.848 ± 0.021 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 224.0 | 1.4 | 10.0 | 12.6 |
| small ResNet + CBAM, attention pool | Cab Franc | 8.4 | 208.2 | 13.6 | 19.8 |
| small ResNet + CBAM, attention pool | Chardonnay | 3.0 | 0.4 | 242.0 | 4.6 |
| small ResNet + CBAM, attention pool | Vidal | 10.0 | 25.2 | 10.8 | 204.0 |
