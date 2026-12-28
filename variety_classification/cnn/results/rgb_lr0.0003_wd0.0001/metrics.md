# Variety CNN: CNN, mean pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN, mean pool | 0.886 ± 0.011 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN, mean pool | Baco | 0.936 ± 0.028 | 0.893 ± 0.022 |
| CNN, mean pool | Cab Franc | 0.861 ± 0.025 | 0.874 ± 0.041 |
| CNN, mean pool | Chardonnay | 0.942 ± 0.017 | 0.915 ± 0.036 |
| CNN, mean pool | Vidal | 0.807 ± 0.044 | 0.865 ± 0.022 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN, mean pool | Baco | 232.2 | 1.4 | 7.0 | 7.4 |
| CNN, mean pool | Cab Franc | 8.2 | 215.2 | 9.8 | 16.8 |
| CNN, mean pool | Chardonnay | 7.2 | 0.0 | 235.4 | 7.4 |
| CNN, mean pool | Vidal | 12.6 | 30.2 | 5.4 | 201.8 |
