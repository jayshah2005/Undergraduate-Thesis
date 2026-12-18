# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.646 ± 0.017 | 0.599 ± 0.035 | 0.729 ± 0.030 | 0.796 ± 0.013 | 0.683 ± 0.023 |
| CNN + ECA, mean pool | 0.652 ± 0.024 | 0.623 ± 0.092 | 0.702 ± 0.111 | 0.792 ± 0.036 | 0.693 ± 0.043 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 381.8 | 255.2 | 98.0 | 263.0 |
| CNN + ECA, mean pool | 396.8 | 240.2 | 107.4 | 253.6 |
