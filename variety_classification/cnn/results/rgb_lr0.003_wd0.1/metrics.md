# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.887 ± 0.013 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.909 ± 0.037 | 0.916 ± 0.019 |
| CNN, mean pool | Cab Franc | 0.878 ± 0.030 | 0.876 ± 0.062 |
| CNN, mean pool | Chardonnay | 0.936 ± 0.014 | 0.896 ± 0.044 |
| CNN, mean pool | Vidal | 0.826 ± 0.035 | 0.865 ± 0.016 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 225.4 | 5.8 | 9.6 | 7.2 |
| CNN, mean pool | Cab Franc | 6.8 | 219.4 | 9.0 | 14.8 |
| CNN, mean pool | Chardonnay | 5.4 | 0.4 | 234.0 | 10.2 |
| CNN, mean pool | Vidal | 8.4 | 26.0 | 9.2 | 206.4 |
