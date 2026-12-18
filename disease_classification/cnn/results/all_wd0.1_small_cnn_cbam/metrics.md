# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.658 ± 0.012 | 0.593 ± 0.048 | 0.771 ± 0.052 | 0.823 ± 0.025 | 0.688 ± 0.026 |
| CNN + CBAM, mean pool | 0.650 ± 0.014 | 0.587 ± 0.039 | 0.761 ± 0.037 | 0.813 ± 0.015 | 0.681 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 377.8 | 259.2 | 82.6 | 278.4 |
| CNN + CBAM, mean pool | 373.8 | 263.2 | 86.4 | 274.6 |
