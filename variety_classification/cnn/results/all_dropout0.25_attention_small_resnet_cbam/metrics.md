# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.893 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.917 ± 0.080 | 0.969 ± 0.043 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.885 ± 0.048 | 0.833 ± 0.057 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.961 ± 0.038 | 0.988 ± 0.012 |
| small ResNet + CBAM, attention pool | Vidal | 0.811 ± 0.015 | 0.806 ± 0.045 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 227.4 | 2.0 | 1.6 | 17.0 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.2 | 221.2 | 1.2 | 27.4 |
| small ResNet + CBAM, attention pool | Chardonnay | 1.4 | 3.2 | 240.2 | 5.2 |
| small ResNet + CBAM, attention pool | Vidal | 6.4 | 40.6 | 0.2 | 202.8 |
