# Variety CNN: CNN + CBAM, mean pool, 204 bands: every metric

## Variety (4 classes), all 998 leaves (998 leaves)

| model | accuracy [95% CI] |
|---|---|
| CNN + CBAM, mean pool | 0.897 [0.885, 0.909] |

| model | variety | recall | precision |
|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 0.976 | 0.964 |
| CNN + CBAM, mean pool | Cab Franc | 0.852 | 0.839 |
| CNN + CBAM, mean pool | Chardonnay | 0.968 | 0.988 |
| CNN + CBAM, mean pool | Vidal | 0.792 | 0.798 |

**Confusion counts**

| model | true \ predicted | Baco | Cab Franc | Chardonnay | Vidal |
|---|---|---|---|---|---|
| CNN + CBAM, mean pool | Baco | 242 | 0 | 0 | 6 |
| CNN + CBAM, mean pool | Cab Franc | 0 | 213 | 1 | 36 |
| CNN + CBAM, mean pool | Chardonnay | 0 | 0 | 242 | 8 |
| CNN + CBAM, mean pool | Vidal | 9 | 41 | 2 | 198 |
