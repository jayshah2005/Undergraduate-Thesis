# Variety CNN: small ResNet + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| small ResNet + ECA, mean pool | 0.890 ± 0.023 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 0.940 ± 0.034 | 0.905 ± 0.061 |
| small ResNet + ECA, mean pool | Cab Franc | 0.887 ± 0.037 | 0.873 ± 0.020 |
| small ResNet + ECA, mean pool | Chardonnay | 0.964 ± 0.019 | 0.912 ± 0.032 |
| small ResNet + ECA, mean pool | Vidal | 0.770 ± 0.046 | 0.871 ± 0.029 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| small ResNet + ECA, mean pool | Baco | 233.2 | 0.6 | 6.4 | 7.8 |
| small ResNet + ECA, mean pool | Cab Franc | 5.4 | 221.8 | 7.4 | 15.4 |
| small ResNet + ECA, mean pool | Chardonnay | 3.6 | 0.0 | 241.0 | 5.4 |
| small ResNet + ECA, mean pool | Vidal | 16.2 | 31.6 | 9.6 | 192.6 |
