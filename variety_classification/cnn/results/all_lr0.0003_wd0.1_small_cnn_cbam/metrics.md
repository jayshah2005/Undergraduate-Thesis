# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.911 ± 0.016 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.988 ± 0.014 | 0.973 ± 0.036 |
| CNN + CBAM, mean pool | Cab Franc | 0.858 ± 0.058 | 0.864 ± 0.076 |
| CNN + CBAM, mean pool | Chardonnay | 0.976 ± 0.017 | 0.973 ± 0.025 |
| CNN + CBAM, mean pool | Vidal | 0.825 ± 0.058 | 0.842 ± 0.037 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 245.0 | 0.0 | 1.2 | 1.8 |
| CNN + CBAM, mean pool | Cab Franc | 0.2 | 214.4 | 3.6 | 31.8 |
| CNN + CBAM, mean pool | Chardonnay | 0.2 | 0.2 | 244.0 | 5.6 |
| CNN + CBAM, mean pool | Vidal | 6.6 | 35.2 | 2.0 | 206.2 |
