# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.640 ± 0.018 | 0.569 ± 0.047 | 0.765 ± 0.033 | 0.811 ± 0.009 | 0.668 ± 0.029 |
| CNN + CBAM, mean pool | 0.669 ± 0.024 | 0.637 ± 0.031 | 0.726 ± 0.036 | 0.804 ± 0.023 | 0.711 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 362.4 | 274.6 | 85.0 | 276.0 |
| CNN + CBAM, mean pool | 406.0 | 231.0 | 99.0 | 262.0 |
