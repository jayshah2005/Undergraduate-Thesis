# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.889 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.901 ± 0.040 | 0.920 ± 0.033 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.874 ± 0.035 | 0.887 ± 0.037 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.966 ± 0.010 | 0.896 ± 0.031 |
| small ResNet + CBAM, attention pool | Vidal | 0.817 ± 0.064 | 0.859 ± 0.036 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 223.4 | 1.2 | 12.8 | 10.6 |
| small ResNet + CBAM, attention pool | Cab Franc | 4.4 | 218.6 | 8.8 | 18.2 |
| small ResNet + CBAM, attention pool | Chardonnay | 3.4 | 0.0 | 241.4 | 5.2 |
| small ResNet + CBAM, attention pool | Vidal | 12.0 | 27.2 | 6.6 | 204.2 |
