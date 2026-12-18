# Variety CNN: CNN + ECA, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.889 ± 0.015 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.961 ± 0.025 | 0.914 ± 0.077 |
| CNN + ECA, attention pool | Cab Franc | 0.841 ± 0.052 | 0.853 ± 0.042 |
| CNN + ECA, attention pool | Chardonnay | 0.979 ± 0.027 | 0.925 ± 0.072 |
| CNN + ECA, attention pool | Vidal | 0.775 ± 0.016 | 0.872 ± 0.057 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 238.4 | 0.6 | 2.8 | 6.2 |
| CNN + ECA, attention pool | Cab Franc | 6.0 | 210.2 | 13.4 | 20.4 |
| CNN + ECA, attention pool | Chardonnay | 2.2 | 0.6 | 244.8 | 2.4 |
| CNN + ECA, attention pool | Vidal | 15.8 | 35.4 | 5.0 | 193.8 |
