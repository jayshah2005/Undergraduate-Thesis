# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.645 ± 0.032 | 0.810 ± 0.068 | 0.588 ± 0.057 | 0.406 ± 0.023 | 0.539 ± 0.023 |
| CNN + CBAM, mean pool | 0.659 ± 0.024 | 0.791 ± 0.082 | 0.614 ± 0.052 | 0.415 ± 0.018 | 0.543 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 207.4 | 48.6 | 305.8 | 436.2 |
| CNN + CBAM, mean pool | 202.4 | 53.6 | 286.4 | 455.6 |
