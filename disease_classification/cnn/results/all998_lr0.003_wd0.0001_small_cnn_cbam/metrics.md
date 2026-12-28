# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.627 ± 0.035 | 0.841 ± 0.046 | 0.554 ± 0.049 | 0.395 ± 0.025 | 0.537 ± 0.027 |
| CNN + CBAM, mean pool | 0.645 ± 0.042 | 0.851 ± 0.052 | 0.574 ± 0.050 | 0.409 ± 0.035 | 0.552 ± 0.039 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 215.2 | 40.8 | 331.0 | 411.0 |
| CNN + CBAM, mean pool | 217.8 | 38.2 | 316.2 | 425.8 |
