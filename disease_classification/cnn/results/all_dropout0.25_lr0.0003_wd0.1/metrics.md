# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.652 ± 0.028 | 0.603 ± 0.071 | 0.737 ± 0.058 | 0.804 ± 0.020 | 0.687 ± 0.042 |
| CNN, mean pool | 0.654 ± 0.023 | 0.614 ± 0.049 | 0.724 ± 0.036 | 0.797 ± 0.013 | 0.693 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 384.2 | 252.8 | 94.8 | 266.2 |
| CNN, mean pool | 391.0 | 246.0 | 99.6 | 261.4 |
