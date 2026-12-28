# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.885 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.888 ± 0.074 | 0.934 ± 0.014 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.850 ± 0.042 | 0.885 ± 0.026 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.972 ± 0.005 | 0.890 ± 0.020 |
| small ResNet + CBAM, mean pool | Vidal | 0.830 ± 0.042 | 0.838 ± 0.037 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 220.2 | 1.6 | 11.0 | 15.2 |
| small ResNet + CBAM, mean pool | Cab Franc | 7.4 | 212.6 | 9.6 | 20.4 |
| small ResNet + CBAM, mean pool | Chardonnay | 1.8 | 0.0 | 243.0 | 5.2 |
| small ResNet + CBAM, mean pool | Vidal | 6.4 | 26.4 | 9.6 | 207.6 |
