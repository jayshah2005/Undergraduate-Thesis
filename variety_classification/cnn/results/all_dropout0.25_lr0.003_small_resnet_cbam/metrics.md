# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.888 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.944 ± 0.041 | 0.926 ± 0.082 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.858 ± 0.073 | 0.852 ± 0.060 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.956 ± 0.037 | 0.949 ± 0.047 |
| small ResNet + CBAM, mean pool | Vidal | 0.796 ± 0.026 | 0.839 ± 0.065 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 234.0 | 0.0 | 5.4 | 8.6 |
| small ResNet + CBAM, mean pool | Cab Franc | 3.4 | 214.6 | 6.4 | 25.6 |
| small ResNet + CBAM, mean pool | Chardonnay | 2.6 | 3.0 | 239.0 | 5.4 |
| small ResNet + CBAM, mean pool | Vidal | 13.6 | 35.6 | 1.8 | 199.0 |
