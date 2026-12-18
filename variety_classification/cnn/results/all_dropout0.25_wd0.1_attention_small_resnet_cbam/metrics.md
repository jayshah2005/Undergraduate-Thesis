# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.899 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.978 ± 0.029 | 0.948 ± 0.058 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.874 ± 0.034 | 0.866 ± 0.074 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.927 ± 0.084 | 0.983 ± 0.021 |
| small ResNet + CBAM, attention pool | Vidal | 0.818 ± 0.024 | 0.815 ± 0.027 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 242.6 | 0.2 | 3.0 | 2.2 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.2 | 218.6 | 0.6 | 30.6 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.6 | 3.8 | 231.8 | 13.8 |
| small ResNet + CBAM, attention pool | Vidal | 13.2 | 31.8 | 0.6 | 204.4 |
