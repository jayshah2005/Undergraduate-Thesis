# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.904 ± 0.011 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.975 ± 0.014 | 0.981 ± 0.025 |
| CNN + CBAM, attention pool | Cab Franc | 0.865 ± 0.049 | 0.820 ± 0.010 |
| CNN + CBAM, attention pool | Chardonnay | 0.982 ± 0.017 | 0.972 ± 0.018 |
| CNN + CBAM, attention pool | Vidal | 0.795 ± 0.018 | 0.850 ± 0.060 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 241.8 | 0.6 | 1.4 | 4.2 |
| CNN + CBAM, attention pool | Cab Franc | 0.8 | 216.2 | 3.8 | 29.2 |
| CNN + CBAM, attention pool | Chardonnay | 0.0 | 1.6 | 245.6 | 2.8 |
| CNN + CBAM, attention pool | Vidal | 4.0 | 45.2 | 2.0 | 198.8 |
