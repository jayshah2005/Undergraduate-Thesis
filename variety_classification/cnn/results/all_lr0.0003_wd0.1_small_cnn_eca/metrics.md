# Variety CNN: CNN + ECA, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + ECA, mean pool | 0.874 ± 0.032 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + ECA, mean pool | Baco | 0.952 ± 0.042 | 0.971 ± 0.017 |
| CNN + ECA, mean pool | Cab Franc | 0.841 ± 0.053 | 0.775 ± 0.045 |
| CNN + ECA, mean pool | Chardonnay | 0.976 ± 0.026 | 0.937 ± 0.047 |
| CNN + ECA, mean pool | Vidal | 0.726 ± 0.062 | 0.816 ± 0.059 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + ECA, mean pool | Baco | 236.0 | 0.0 | 4.0 | 8.0 |
| CNN + ECA, mean pool | Cab Franc | 1.8 | 210.2 | 7.0 | 31.0 |
| CNN + ECA, mean pool | Chardonnay | 0.2 | 3.6 | 244.0 | 2.2 |
| CNN + ECA, mean pool | Vidal | 5.0 | 57.6 | 5.8 | 181.6 |
