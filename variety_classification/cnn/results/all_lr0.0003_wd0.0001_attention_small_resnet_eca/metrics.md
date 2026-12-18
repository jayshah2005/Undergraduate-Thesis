# Variety CNN: small ResNet + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, attention pool | 0.908 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 0.968 ± 0.027 | 0.972 ± 0.025 |
| small ResNet + ECA, attention pool | Cab Franc | 0.921 ± 0.029 | 0.823 ± 0.032 |
| small ResNet + ECA, attention pool | Chardonnay | 0.962 ± 0.042 | 0.973 ± 0.021 |
| small ResNet + ECA, attention pool | Vidal | 0.782 ± 0.015 | 0.876 ± 0.047 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, attention pool | Baco | 240.0 | 0.2 | 1.8 | 6.0 |
| small ResNet + ECA, attention pool | Cab Franc | 0.2 | 230.2 | 2.8 | 16.8 |
| small ResNet + ECA, attention pool | Chardonnay | 0.4 | 3.8 | 240.4 | 5.4 |
| small ResNet + ECA, attention pool | Vidal | 6.4 | 46.0 | 2.2 | 195.4 |
