# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.892 ± 0.029 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.946 ± 0.040 | 0.957 ± 0.029 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.859 ± 0.064 | 0.851 ± 0.032 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.954 ± 0.028 | 0.964 ± 0.038 |
| small ResNet + CBAM, attention pool | Vidal | 0.808 ± 0.034 | 0.808 ± 0.084 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 234.6 | 0.0 | 4.8 | 8.6 |
| small ResNet + CBAM, attention pool | Cab Franc | 1.6 | 214.8 | 2.0 | 31.6 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.4 | 1.4 | 238.6 | 9.6 |
| small ResNet + CBAM, attention pool | Vidal | 8.6 | 36.8 | 2.6 | 202.0 |
