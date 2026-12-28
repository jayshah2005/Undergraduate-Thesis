# Variety CNN: small ResNet, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet, attention pool | 0.841 ± 0.024 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet, attention pool | Baco | 0.818 ± 0.062 | 0.844 ± 0.047 |
| small ResNet, attention pool | Cab Franc | 0.830 ± 0.023 | 0.865 ± 0.026 |
| small ResNet, attention pool | Chardonnay | 0.913 ± 0.039 | 0.843 ± 0.056 |
| small ResNet, attention pool | Vidal | 0.805 ± 0.025 | 0.820 ± 0.033 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet, attention pool | Baco | 202.8 | 3.4 | 24.2 | 17.6 |
| small ResNet, attention pool | Cab Franc | 10.8 | 207.6 | 11.6 | 20.0 |
| small ResNet, attention pool | Chardonnay | 14.2 | 0.6 | 228.2 | 7.0 |
| small ResNet, attention pool | Vidal | 12.6 | 28.6 | 7.6 | 201.2 |
