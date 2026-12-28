# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.890 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.928 ± 0.027 | 0.935 ± 0.027 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.852 ± 0.030 | 0.876 ± 0.029 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.975 ± 0.008 | 0.887 ± 0.015 |
| small ResNet + CBAM, mean pool | Vidal | 0.803 ± 0.033 | 0.861 ± 0.022 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 230.2 | 1.6 | 5.6 | 10.6 |
| small ResNet + CBAM, mean pool | Cab Franc | 8.4 | 213.0 | 10.6 | 18.0 |
| small ResNet + CBAM, mean pool | Chardonnay | 2.0 | 0.0 | 243.8 | 4.2 |
| small ResNet + CBAM, mean pool | Vidal | 5.6 | 28.8 | 14.8 | 200.8 |
