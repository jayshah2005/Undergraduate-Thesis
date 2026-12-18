# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.910 ± 0.018 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.984 ± 0.017 | 0.937 ± 0.050 |
| CNN + CBAM, mean pool | Cab Franc | 0.890 ± 0.068 | 0.854 ± 0.067 |
| CNN + CBAM, mean pool | Chardonnay | 0.994 ± 0.002 | 0.953 ± 0.019 |
| CNN + CBAM, mean pool | Vidal | 0.774 ± 0.040 | 0.915 ± 0.086 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 244.0 | 1.6 | 1.0 | 1.4 |
| CNN + CBAM, mean pool | Cab Franc | 5.6 | 222.6 | 4.2 | 17.6 |
| CNN + CBAM, mean pool | Chardonnay | 0.0 | 0.4 | 248.4 | 1.2 |
| CNN + CBAM, mean pool | Vidal | 11.2 | 38.0 | 7.2 | 193.6 |
