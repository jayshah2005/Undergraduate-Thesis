# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.879 ± 0.025 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.944 ± 0.027 | 0.873 ± 0.123 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.864 ± 0.063 | 0.846 ± 0.109 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.946 ± 0.052 | 0.948 ± 0.035 |
| small ResNet + CBAM, attention pool | Vidal | 0.763 ± 0.038 | 0.890 ± 0.014 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 234.2 | 1.6 | 6.0 | 6.2 |
| small ResNet + CBAM, attention pool | Cab Franc | 13.6 | 216.0 | 4.8 | 15.6 |
| small ResNet + CBAM, attention pool | Chardonnay | 5.2 | 6.4 | 236.6 | 1.8 |
| small ResNet + CBAM, attention pool | Vidal | 20.2 | 36.4 | 2.6 | 190.8 |
