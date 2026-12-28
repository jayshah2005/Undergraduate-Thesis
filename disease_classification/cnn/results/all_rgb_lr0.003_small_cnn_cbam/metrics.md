# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.644 ± 0.014 | 0.600 ± 0.036 | 0.722 ± 0.045 | 0.793 ± 0.021 | 0.682 ± 0.020 |
| CNN + CBAM, mean pool | 0.641 ± 0.014 | 0.593 ± 0.042 | 0.727 ± 0.036 | 0.794 ± 0.011 | 0.678 ± 0.025 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 382.0 | 255.0 | 100.2 | 260.8 |
| CNN + CBAM, mean pool | 377.6 | 259.4 | 98.4 | 262.6 |
