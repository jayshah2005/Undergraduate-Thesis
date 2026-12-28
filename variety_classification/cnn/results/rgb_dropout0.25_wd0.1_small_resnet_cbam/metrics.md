# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.897 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.933 ± 0.035 | 0.953 ± 0.012 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.863 ± 0.026 | 0.875 ± 0.023 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.971 ± 0.003 | 0.907 ± 0.036 |
| small ResNet + CBAM, mean pool | Vidal | 0.822 ± 0.021 | 0.857 ± 0.023 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 231.4 | 0.4 | 6.2 | 10.0 |
| small ResNet + CBAM, mean pool | Cab Franc | 5.0 | 215.8 | 9.6 | 19.6 |
| small ResNet + CBAM, mean pool | Chardonnay | 2.0 | 0.2 | 242.8 | 5.0 |
| small ResNet + CBAM, mean pool | Vidal | 4.6 | 30.6 | 9.4 | 205.4 |
