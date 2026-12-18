# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.658 ± 0.013 | 0.604 ± 0.039 | 0.752 ± 0.037 | 0.812 ± 0.013 | 0.692 ± 0.021 |
| CNN + CBAM, mean pool | 0.664 ± 0.012 | 0.619 ± 0.048 | 0.743 ± 0.055 | 0.811 ± 0.024 | 0.701 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 385.0 | 252.0 | 89.4 | 271.6 |
| CNN + CBAM, mean pool | 394.2 | 242.8 | 92.8 | 268.2 |
