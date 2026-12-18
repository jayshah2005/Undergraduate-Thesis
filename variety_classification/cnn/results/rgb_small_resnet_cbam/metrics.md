# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.882 ± 0.028 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.899 ± 0.016 | 0.931 ± 0.029 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.842 ± 0.045 | 0.890 ± 0.024 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.977 ± 0.005 | 0.867 ± 0.043 |
| small ResNet + CBAM, mean pool | Vidal | 0.809 ± 0.072 | 0.846 ± 0.050 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 223.0 | 1.8 | 11.6 | 11.6 |
| small ResNet + CBAM, mean pool | Cab Franc | 7.4 | 210.6 | 10.8 | 21.2 |
| small ResNet + CBAM, mean pool | Chardonnay | 1.4 | 0.2 | 244.2 | 4.2 |
| small ResNet + CBAM, mean pool | Vidal | 8.0 | 24.0 | 15.8 | 202.2 |
