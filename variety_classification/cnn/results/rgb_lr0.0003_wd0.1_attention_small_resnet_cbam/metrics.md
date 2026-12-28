# Variety CNN: small ResNet + CBAM, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, attention pool | 0.903 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 0.931 ± 0.021 | 0.953 ± 0.013 |
| small ResNet + CBAM, attention pool | Cab Franc | 0.890 ± 0.009 | 0.886 ± 0.020 |
| small ResNet + CBAM, attention pool | Chardonnay | 0.967 ± 0.009 | 0.903 ± 0.022 |
| small ResNet + CBAM, attention pool | Vidal | 0.825 ± 0.042 | 0.872 ± 0.023 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, attention pool | Baco | 231.0 | 1.6 | 8.8 | 6.6 |
| small ResNet + CBAM, attention pool | Cab Franc | 3.8 | 222.4 | 6.4 | 17.4 |
| small ResNet + CBAM, attention pool | Chardonnay | 1.4 | 0.6 | 241.8 | 6.2 |
| small ResNet + CBAM, attention pool | Vidal | 6.2 | 26.6 | 11.0 | 206.2 |
