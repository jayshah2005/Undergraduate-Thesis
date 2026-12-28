# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.897 ± 0.025 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.913 ± 0.048 | 0.924 ± 0.040 |
| CNN + CBAM, mean pool | Cab Franc | 0.878 ± 0.024 | 0.897 ± 0.038 |
| CNN + CBAM, mean pool | Chardonnay | 0.971 ± 0.013 | 0.911 ± 0.033 |
| CNN + CBAM, mean pool | Vidal | 0.825 ± 0.029 | 0.857 ± 0.042 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 226.4 | 1.4 | 8.2 | 12.0 |
| CNN + CBAM, mean pool | Cab Franc | 8.0 | 219.4 | 4.6 | 18.0 |
| CNN + CBAM, mean pool | Chardonnay | 2.4 | 0.2 | 242.8 | 4.6 |
| CNN + CBAM, mean pool | Vidal | 8.6 | 24.0 | 11.2 | 206.2 |
