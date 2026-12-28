# Variety CNN: CNN + ECA, attention pool, RGB: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, attention pool | 0.890 ± 0.010 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, attention pool | Baco | 0.902 ± 0.030 | 0.921 ± 0.017 |
| CNN + ECA, attention pool | Cab Franc | 0.870 ± 0.021 | 0.911 ± 0.021 |
| CNN + ECA, attention pool | Chardonnay | 0.946 ± 0.007 | 0.883 ± 0.039 |
| CNN + ECA, attention pool | Vidal | 0.843 ± 0.035 | 0.851 ± 0.033 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | Baco | 223.6 | 0.2 | 12.6 | 11.6 |
| CNN + ECA, attention pool | Cab Franc | 2.4 | 217.4 | 11.8 | 18.4 |
| CNN + ECA, attention pool | Chardonnay | 5.8 | 0.4 | 236.6 | 7.2 |
| CNN + ECA, attention pool | Vidal | 11.0 | 20.8 | 7.4 | 210.8 |
