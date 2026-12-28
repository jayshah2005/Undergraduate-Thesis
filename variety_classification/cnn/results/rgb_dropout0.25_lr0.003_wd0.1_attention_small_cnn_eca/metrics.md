# Variety CNN: CNN + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.883 ± 0.019 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.873 ± 0.053 | 0.940 ± 0.022 |
| CNN + ECA, attention pool | Cab Franc | 0.887 ± 0.032 | 0.876 ± 0.044 |
| CNN + ECA, attention pool | Chardonnay | 0.951 ± 0.015 | 0.891 ± 0.036 |
| CNN + ECA, attention pool | Vidal | 0.822 ± 0.047 | 0.835 ± 0.036 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 216.4 | 2.6 | 12.6 | 16.4 |
| CNN + ECA, attention pool | Cab Franc | 4.2 | 221.8 | 7.2 | 16.8 |
| CNN + ECA, attention pool | Chardonnay | 4.2 | 0.4 | 237.8 | 7.6 |
| CNN + ECA, attention pool | Vidal | 5.6 | 29.2 | 9.8 | 205.4 |
