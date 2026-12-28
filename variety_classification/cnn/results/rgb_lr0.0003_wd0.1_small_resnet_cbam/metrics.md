# Variety CNN: small ResNet + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + CBAM, mean pool | 0.898 ± 0.027 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 0.901 ± 0.059 | 0.962 ± 0.027 |
| small ResNet + CBAM, mean pool | Cab Franc | 0.889 ± 0.029 | 0.873 ± 0.025 |
| small ResNet + CBAM, mean pool | Chardonnay | 0.976 ± 0.012 | 0.911 ± 0.042 |
| small ResNet + CBAM, mean pool | Vidal | 0.826 ± 0.038 | 0.853 ± 0.054 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + CBAM, mean pool | Baco | 223.4 | 2.8 | 6.6 | 15.2 |
| small ResNet + CBAM, mean pool | Cab Franc | 3.6 | 222.2 | 7.2 | 17.0 |
| small ResNet + CBAM, mean pool | Chardonnay | 2.0 | 0.2 | 244.0 | 3.8 |
| small ResNet + CBAM, mean pool | Vidal | 3.6 | 29.4 | 10.6 | 206.4 |
