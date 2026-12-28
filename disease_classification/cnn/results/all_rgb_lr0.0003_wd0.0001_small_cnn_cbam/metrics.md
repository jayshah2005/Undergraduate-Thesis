# Disease CNN: CNN + CBAM, all 998 leaves, RGB: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.656 ± 0.009 | 0.590 ± 0.019 | 0.773 ± 0.014 | 0.821 ± 0.006 | 0.686 ± 0.013 |
| CNN + CBAM, mean pool | 0.661 ± 0.005 | 0.597 ± 0.019 | 0.773 ± 0.024 | 0.823 ± 0.011 | 0.692 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 375.6 | 261.4 | 81.8 | 279.2 |
| CNN + CBAM, mean pool | 380.6 | 256.4 | 82.0 | 279.0 |
