# Variety CNN: CNN + CBAM, attention pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, attention pool | 0.866 ± 0.040 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 0.872 ± 0.093 | 0.929 ± 0.073 |
| CNN + CBAM, attention pool | Cab Franc | 0.870 ± 0.095 | 0.856 ± 0.082 |
| CNN + CBAM, attention pool | Chardonnay | 0.976 ± 0.019 | 0.902 ± 0.122 |
| CNN + CBAM, attention pool | Vidal | 0.747 ± 0.050 | 0.820 ± 0.075 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | Baco | 216.2 | 4.8 | 16.0 | 11.0 |
| CNN + CBAM, attention pool | Cab Franc | 0.6 | 217.6 | 4.4 | 27.4 |
| CNN + CBAM, attention pool | Chardonnay | 0.2 | 1.2 | 244.0 | 4.6 |
| CNN + CBAM, attention pool | Vidal | 18.2 | 34.0 | 11.0 | 186.8 |
