# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.872 ± 0.022 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.905 ± 0.039 | 0.913 ± 0.122 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.861 ± 0.048 | 0.854 ± 0.076 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.948 ± 0.066 | 0.961 ± 0.027 |
| small ResNet + CBAM, attention pool | Vidal | 0.775 ± 0.018 | 0.792 ± 0.088 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 224.4 | 0.0 | 1.2 | 22.4 |
| small ResNet + CBAM, attention pool | Cab Franc | 7.2 | 215.2 | 5.6 | 22.0 |
| small ResNet + CBAM, attention pool | Chardonnay | 1.4 | 2.4 | 237.0 | 9.2 |
| small ResNet + CBAM, attention pool | Vidal | 16.8 | 36.2 | 3.2 | 193.8 |
