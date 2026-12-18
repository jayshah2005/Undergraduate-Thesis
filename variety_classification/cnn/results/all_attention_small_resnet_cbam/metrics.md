# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.882 ± 0.029 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.953 ± 0.032 | 0.969 ± 0.037 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.823 ± 0.030 | 0.832 ± 0.087 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.965 ± 0.061 | 0.953 ± 0.057 |
| small ResNet + CBAM, attention pool | Vidal | 0.789 ± 0.059 | 0.791 ± 0.054 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 236.4 | 0.4 | 1.8 | 9.4 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.2 | 205.8 | 7.4 | 36.6 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.0 | 2.6 | 241.2 | 6.2 |
| small ResNet + CBAM, attention pool | Vidal | 7.6 | 41.6 | 3.6 | 197.2 |
