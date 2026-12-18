# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.894 ± 0.021 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.956 ± 0.034 | 0.972 ± 0.034 |
| CNN + ECA, attention pool | Cab Franc | 0.862 ± 0.065 | 0.832 ± 0.078 |
| CNN + ECA, attention pool | Chardonnay | 0.942 ± 0.076 | 0.969 ± 0.013 |
| CNN + ECA, attention pool | Vidal | 0.816 ± 0.076 | 0.825 ± 0.080 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 237.0 | 0.4 | 3.6 | 7.0 |
| CNN + ECA, attention pool | Cab Franc | 0.2 | 215.4 | 2.4 | 32.0 |
| CNN + ECA, attention pool | Chardonnay | 0.4 | 7.6 | 235.4 | 6.6 |
| CNN + ECA, attention pool | Vidal | 6.6 | 37.6 | 1.8 | 204.0 |
