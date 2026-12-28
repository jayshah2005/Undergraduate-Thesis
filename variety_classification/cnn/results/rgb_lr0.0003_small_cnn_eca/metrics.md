# Variety CNN: CNN + ECA, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.890 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.898 ± 0.057 | 0.904 ± 0.037 |
| CNN + ECA, mean pool | Cab Franc | 0.885 ± 0.023 | 0.880 ± 0.026 |
| CNN + ECA, mean pool | Chardonnay | 0.975 ± 0.004 | 0.893 ± 0.039 |
| CNN + ECA, mean pool | Vidal | 0.802 ± 0.029 | 0.886 ± 0.026 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 222.8 | 1.0 | 18.0 | 6.2 |
| CNN + ECA, mean pool | Cab Franc | 7.2 | 221.2 | 6.0 | 15.6 |
| CNN + ECA, mean pool | Chardonnay | 2.2 | 0.0 | 243.8 | 4.0 |
| CNN + ECA, mean pool | Vidal | 14.8 | 29.2 | 5.6 | 200.4 |
