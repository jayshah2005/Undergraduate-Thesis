# Variety CNN: CNN + CBAM, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.923 ± 0.007 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.948 ± 0.029 | 0.966 ± 0.023 |
| CNN + CBAM, mean pool | Cab Franc | 0.885 ± 0.026 | 0.916 ± 0.037 |
| CNN + CBAM, mean pool | Chardonnay | 0.983 ± 0.003 | 0.924 ± 0.022 |
| CNN + CBAM, mean pool | Vidal | 0.876 ± 0.033 | 0.890 ± 0.023 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 235.2 | 0.8 | 6.2 | 5.8 |
| CNN + CBAM, mean pool | Cab Franc | 5.4 | 221.2 | 5.4 | 18.0 |
| CNN + CBAM, mean pool | Chardonnay | 0.8 | 0.0 | 245.8 | 3.4 |
| CNN + CBAM, mean pool | Vidal | 2.2 | 20.0 | 8.8 | 219.0 |
