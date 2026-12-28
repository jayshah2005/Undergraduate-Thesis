# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.890 ± 0.023 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.917 ± 0.044 | 0.940 ± 0.034 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.857 ± 0.040 | 0.884 ± 0.044 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.974 ± 0.010 | 0.882 ± 0.030 |
| small ResNet + CBAM, mean pool | Vidal | 0.814 ± 0.024 | 0.861 ± 0.044 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 227.4 | 1.2 | 6.8 | 12.6 |
| small ResNet + CBAM, mean pool | Cab Franc | 5.8 | 214.2 | 13.8 | 16.2 |
| small ResNet + CBAM, mean pool | Chardonnay | 1.8 | 0.2 | 243.6 | 4.4 |
| small ResNet + CBAM, mean pool | Vidal | 7.2 | 27.2 | 12.2 | 203.4 |
