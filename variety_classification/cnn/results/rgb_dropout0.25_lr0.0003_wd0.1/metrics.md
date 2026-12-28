# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.891 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.951 ± 0.027 | 0.910 ± 0.017 |
| CNN, mean pool | Cab Franc | 0.873 ± 0.030 | 0.864 ± 0.028 |
| CNN, mean pool | Chardonnay | 0.950 ± 0.009 | 0.911 ± 0.032 |
| CNN, mean pool | Vidal | 0.792 ± 0.037 | 0.880 ± 0.018 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 235.8 | 1.8 | 7.6 | 2.8 |
| CNN, mean pool | Cab Franc | 4.0 | 218.2 | 10.2 | 17.6 |
| CNN, mean pool | Chardonnay | 5.6 | 0.2 | 237.6 | 6.6 |
| CNN, mean pool | Vidal | 13.8 | 32.4 | 5.8 | 198.0 |
