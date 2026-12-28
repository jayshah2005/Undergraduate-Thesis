# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.886 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.931 ± 0.013 | 0.926 ± 0.032 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.834 ± 0.034 | 0.872 ± 0.042 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.974 ± 0.007 | 0.891 ± 0.053 |
| small ResNet + CBAM, mean pool | Vidal | 0.804 ± 0.068 | 0.857 ± 0.023 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 231.0 | 1.4 | 6.2 | 9.4 |
| small ResNet + CBAM, mean pool | Cab Franc | 9.8 | 208.4 | 12.4 | 19.4 |
| small ResNet + CBAM, mean pool | Chardonnay | 1.2 | 0.2 | 243.6 | 5.0 |
| small ResNet + CBAM, mean pool | Vidal | 7.6 | 29.4 | 12.0 | 201.0 |
