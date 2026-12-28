# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.896 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.912 ± 0.043 | 0.944 ± 0.013 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.869 ± 0.040 | 0.890 ± 0.044 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.967 ± 0.014 | 0.886 ± 0.016 |
| small ResNet + CBAM, attention pool | Vidal | 0.836 ± 0.040 | 0.867 ± 0.027 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 226.2 | 2.0 | 8.2 | 11.6 |
| small ResNet + CBAM, attention pool | Cab Franc | 4.8 | 217.2 | 11.4 | 16.6 |
| small ResNet + CBAM, attention pool | Chardonnay | 3.2 | 1.0 | 241.8 | 4.0 |
| small ResNet + CBAM, attention pool | Vidal | 5.4 | 24.0 | 11.6 | 209.0 |
