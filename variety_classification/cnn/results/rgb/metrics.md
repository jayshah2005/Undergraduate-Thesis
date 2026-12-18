# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.896 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.910 ± 0.032 | 0.918 ± 0.030 |
| CNN, mean pool | Cab Franc | 0.897 ± 0.022 | 0.895 ± 0.039 |
| CNN, mean pool | Chardonnay | 0.958 ± 0.015 | 0.922 ± 0.016 |
| CNN, mean pool | Vidal | 0.821 ± 0.027 | 0.853 ± 0.052 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 225.8 | 1.4 | 8.0 | 12.8 |
| CNN, mean pool | Cab Franc | 2.8 | 224.2 | 6.2 | 16.8 |
| CNN, mean pool | Chardonnay | 4.2 | 0.0 | 239.4 | 6.4 |
| CNN, mean pool | Vidal | 13.4 | 25.2 | 6.2 | 205.2 |
