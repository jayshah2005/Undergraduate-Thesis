# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.638 ± 0.029 | 0.560 ± 0.058 | 0.776 ± 0.034 | 0.816 ± 0.016 | 0.663 ± 0.040 |
| CNN + CBAM, mean pool | 0.645 ± 0.013 | 0.592 ± 0.036 | 0.740 ± 0.033 | 0.801 ± 0.012 | 0.680 ± 0.020 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 356.8 | 280.2 | 80.8 | 280.2 |
| CNN + CBAM, mean pool | 377.2 | 259.8 | 94.0 | 267.0 |
