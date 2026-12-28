# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.890 ± 0.017 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.898 ± 0.039 | 0.935 ± 0.029 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.840 ± 0.020 | 0.891 ± 0.042 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.962 ± 0.018 | 0.901 ± 0.028 |
| small ResNet + CBAM, attention pool | Vidal | 0.862 ± 0.029 | 0.841 ± 0.024 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 222.6 | 3.2 | 8.8 | 13.4 |
| small ResNet + CBAM, attention pool | Cab Franc | 7.0 | 210.0 | 11.0 | 22.0 |
| small ResNet + CBAM, attention pool | Chardonnay | 2.2 | 1.8 | 240.4 | 5.6 |
| small ResNet + CBAM, attention pool | Vidal | 6.2 | 21.2 | 7.0 | 215.6 |
