# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.654 ± 0.013 | 0.607 ± 0.036 | 0.738 ± 0.038 | 0.804 ± 0.014 | 0.691 ± 0.020 |
| CNN + ECA, mean pool | 0.675 ± 0.013 | 0.641 ± 0.025 | 0.736 ± 0.039 | 0.811 ± 0.020 | 0.716 ± 0.014 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 386.6 | 250.4 | 94.6 | 266.4 |
| CNN + ECA, mean pool | 408.0 | 229.0 | 95.2 | 265.8 |
