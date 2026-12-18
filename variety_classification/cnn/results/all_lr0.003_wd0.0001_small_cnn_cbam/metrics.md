# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.862 ± 0.037 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.940 ± 0.034 | 0.933 ± 0.057 |
| CNN + CBAM, mean pool | Cab Franc | 0.838 ± 0.085 | 0.825 ± 0.053 |
| CNN + CBAM, mean pool | Chardonnay | 0.912 ± 0.064 | 0.944 ± 0.037 |
| CNN + CBAM, mean pool | Vidal | 0.757 ± 0.025 | 0.769 ± 0.120 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 233.0 | 0.2 | 6.2 | 8.6 |
| CNN + CBAM, mean pool | Cab Franc | 2.6 | 209.6 | 1.0 | 36.8 |
| CNN + CBAM, mean pool | Chardonnay | 0.8 | 5.8 | 228.0 | 15.4 |
| CNN + CBAM, mean pool | Vidal | 14.0 | 40.0 | 6.8 | 189.2 |
