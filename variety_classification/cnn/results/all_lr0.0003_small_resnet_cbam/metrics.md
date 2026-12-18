# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.890 ± 0.023 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.949 ± 0.048 | 0.985 ± 0.017 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.816 ± 0.060 | 0.831 ± 0.026 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.982 ± 0.024 | 0.945 ± 0.018 |
| small ResNet + CBAM, mean pool | Vidal | 0.814 ± 0.033 | 0.808 ± 0.066 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 235.4 | 0.0 | 2.8 | 9.8 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.0 | 204.0 | 10.4 | 35.6 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.0 | 0.0 | 245.4 | 4.6 |
| small ResNet + CBAM, mean pool | Vidal | 3.6 | 41.8 | 1.0 | 203.6 |
