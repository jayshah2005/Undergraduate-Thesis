# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.883 ± 0.011 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.890 ± 0.022 | 0.923 ± 0.034 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.846 ± 0.014 | 0.909 ± 0.035 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.970 ± 0.015 | 0.864 ± 0.021 |
| small ResNet + CBAM, attention pool | Vidal | 0.826 ± 0.043 | 0.845 ± 0.013 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 220.8 | 2.0 | 11.8 | 13.4 |
| small ResNet + CBAM, attention pool | Cab Franc | 6.4 | 211.6 | 13.4 | 18.6 |
| small ResNet + CBAM, attention pool | Chardonnay | 1.4 | 0.2 | 242.4 | 6.0 |
| small ResNet + CBAM, attention pool | Vidal | 11.0 | 19.2 | 13.2 | 206.6 |
