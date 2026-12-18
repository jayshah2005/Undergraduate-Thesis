# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy (mean ± SD) |
|---|---|
| CNN + CBAM, mean pool | 0.889 ± 0.025 |

| model | variety | recall (mean ± SD) | precision (mean ± SD) |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.929 ± 0.073 | 0.920 ± 0.075 |
| CNN + CBAM, mean pool | Cab Franc | 0.890 ± 0.074 | 0.841 ± 0.080 |
| CNN + CBAM, mean pool | Chardonnay | 0.964 ± 0.035 | 0.960 ± 0.050 |
| CNN + CBAM, mean pool | Vidal | 0.775 ± 0.034 | 0.858 ± 0.068 |

**Confusion counts** (mean over seeds)

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 230.4 | 4.2 | 3.4 | 10.0 |
| CNN + CBAM, mean pool | Cab Franc | 4.4 | 222.4 | 2.0 | 21.2 |
| CNN + CBAM, mean pool | Chardonnay | 0.4 | 6.2 | 241.0 | 2.4 |
| CNN + CBAM, mean pool | Vidal | 15.8 | 35.0 | 5.4 | 193.8 |
