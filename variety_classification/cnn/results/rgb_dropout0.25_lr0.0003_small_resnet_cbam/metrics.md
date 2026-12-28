# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.898 ± 0.020 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.899 ± 0.046 | 0.952 ± 0.026 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.867 ± 0.010 | 0.896 ± 0.023 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.982 ± 0.004 | 0.893 ± 0.022 |
| small ResNet + CBAM, mean pool | Vidal | 0.845 ± 0.037 | 0.857 ± 0.037 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 223.0 | 2.2 | 8.8 | 14.0 |
| small ResNet + CBAM, mean pool | Cab Franc | 5.0 | 216.8 | 11.0 | 17.2 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.4 | 0.2 | 245.4 | 4.0 |
| small ResNet + CBAM, mean pool | Vidal | 6.0 | 23.0 | 9.8 | 211.2 |
