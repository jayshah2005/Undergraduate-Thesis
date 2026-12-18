# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.891 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.957 ± 0.021 | 0.928 ± 0.098 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.853 ± 0.050 | 0.852 ± 0.053 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.969 ± 0.027 | 0.985 ± 0.018 |
| small ResNet + CBAM, attention pool | Vidal | 0.785 ± 0.015 | 0.814 ± 0.043 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 237.4 | 0.0 | 1.0 | 9.6 |
| small ResNet + CBAM, attention pool | Cab Franc | 3.2 | 213.2 | 1.4 | 32.2 |
| small ResNet + CBAM, attention pool | Chardonnay | 3.4 | 0.8 | 242.2 | 3.6 |
| small ResNet + CBAM, attention pool | Vidal | 14.8 | 37.6 | 1.4 | 196.2 |
