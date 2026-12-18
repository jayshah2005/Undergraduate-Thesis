# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.872 ± 0.024 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.914 ± 0.063 | 0.874 ± 0.109 |
| CNN + ECA, attention pool | Cab Franc | 0.851 ± 0.052 | 0.879 ± 0.037 |
| CNN + ECA, attention pool | Chardonnay | 0.979 ± 0.021 | 0.882 ± 0.099 |
| CNN + ECA, attention pool | Vidal | 0.744 ± 0.081 | 0.885 ± 0.053 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 226.6 | 1.4 | 15.6 | 4.4 |
| CNN + ECA, attention pool | Cab Franc | 9.0 | 212.8 | 8.8 | 19.4 |
| CNN + ECA, attention pool | Chardonnay | 1.2 | 1.8 | 244.8 | 2.2 |
| CNN + ECA, attention pool | Vidal | 25.6 | 26.8 | 11.6 | 186.0 |
