# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.884 ± 0.012 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.940 ± 0.057 | 0.963 ± 0.074 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.818 ± 0.077 | 0.865 ± 0.068 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.954 ± 0.024 | 0.921 ± 0.063 |
| small ResNet + CBAM, mean pool | Vidal | 0.825 ± 0.033 | 0.813 ± 0.094 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 233.2 | 0.4 | 4.6 | 9.8 |
| small ResNet + CBAM, mean pool | Cab Franc | 2.4 | 204.6 | 12.6 | 30.4 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.2 | 0.8 | 238.6 | 10.4 |
| small ResNet + CBAM, mean pool | Vidal | 7.8 | 31.4 | 4.6 | 206.2 |
