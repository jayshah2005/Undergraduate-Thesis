# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.903 ± 0.011 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.945 ± 0.038 | 0.928 ± 0.028 |
| small ResNet + ECA, mean pool | Cab Franc | 0.914 ± 0.009 | 0.887 ± 0.040 |
| small ResNet + ECA, mean pool | Chardonnay | 0.958 ± 0.011 | 0.909 ± 0.013 |
| small ResNet + ECA, mean pool | Vidal | 0.794 ± 0.064 | 0.887 ± 0.029 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 234.4 | 1.4 | 5.8 | 6.4 |
| small ResNet + ECA, mean pool | Cab Franc | 2.4 | 228.6 | 6.2 | 12.8 |
| small ResNet + ECA, mean pool | Chardonnay | 4.0 | 0.4 | 239.6 | 6.0 |
| small ResNet + ECA, mean pool | Vidal | 11.8 | 27.8 | 12.0 | 198.4 |
