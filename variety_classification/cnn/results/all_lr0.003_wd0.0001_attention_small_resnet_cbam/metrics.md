# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.885 ± 0.022 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.944 ± 0.048 | 0.934 ± 0.073 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.864 ± 0.047 | 0.862 ± 0.067 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.943 ± 0.040 | 0.974 ± 0.019 |
| small ResNet + CBAM, attention pool | Vidal | 0.788 ± 0.008 | 0.787 ± 0.065 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 234.2 | 0.0 | 3.6 | 10.2 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.2 | 216.0 | 1.6 | 32.2 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.0 | 1.6 | 235.8 | 12.6 |
| small ResNet + CBAM, attention pool | Vidal | 18.0 | 33.8 | 1.2 | 197.0 |
