# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.876 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.932 ± 0.045 | 0.988 ± 0.012 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.781 ± 0.019 | 0.864 ± 0.063 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.946 ± 0.066 | 0.955 ± 0.035 |
| small ResNet + CBAM, mean pool | Vidal | 0.846 ± 0.070 | 0.735 ± 0.040 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 231.2 | 0.0 | 4.2 | 12.6 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.0 | 195.2 | 3.2 | 51.6 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.2 | 0.2 | 236.4 | 13.2 |
| small ResNet + CBAM, mean pool | Vidal | 2.6 | 31.6 | 4.2 | 211.6 |
