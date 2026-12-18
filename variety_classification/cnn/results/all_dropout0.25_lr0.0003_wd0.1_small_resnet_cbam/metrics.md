# Variety CNN: small ResNet + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.880 ± 0.027 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.967 ± 0.022 | 0.951 ± 0.068 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.844 ± 0.080 | 0.832 ± 0.081 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.914 ± 0.084 | 0.964 ± 0.035 |
| small ResNet + CBAM, mean pool | Vidal | 0.797 ± 0.010 | 0.809 ± 0.107 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 239.8 | 0.0 | 4.0 | 4.2 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.0 | 211.0 | 4.2 | 34.8 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.8 | 9.0 | 228.4 | 11.8 |
| small ResNet + CBAM, mean pool | Vidal | 12.4 | 37.4 | 1.0 | 199.2 |
