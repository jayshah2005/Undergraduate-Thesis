# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.888 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.954 ± 0.025 | 0.987 ± 0.015 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.826 ± 0.037 | 0.816 ± 0.063 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.983 ± 0.023 | 0.948 ± 0.037 |
| small ResNet + CBAM, mean pool | Vidal | 0.790 ± 0.066 | 0.810 ± 0.038 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 236.6 | 0.4 | 4.4 | 6.6 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.0 | 206.6 | 7.2 | 36.2 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.0 | 0.2 | 245.8 | 4.0 |
| small ResNet + CBAM, mean pool | Vidal | 3.0 | 47.2 | 2.2 | 197.6 |
