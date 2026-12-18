# Variety CNN: small ResNet + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.903 ± 0.009 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.954 ± 0.017 | 0.983 ± 0.011 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.863 ± 0.039 | 0.839 ± 0.048 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.986 ± 0.006 | 0.976 ± 0.018 |
| small ResNet + CBAM, attention pool | Vidal | 0.810 ± 0.061 | 0.823 ± 0.027 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 236.6 | 0.2 | 1.4 | 9.8 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.0 | 215.8 | 3.0 | 31.2 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.0 | 0.4 | 246.4 | 3.2 |
| small ResNet + CBAM, attention pool | Vidal | 4.0 | 41.8 | 1.6 | 202.6 |
