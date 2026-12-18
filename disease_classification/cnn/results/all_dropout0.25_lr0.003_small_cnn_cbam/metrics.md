# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.649 ± 0.020 | 0.606 ± 0.054 | 0.726 ± 0.046 | 0.797 ± 0.016 | 0.687 ± 0.032 |
| CNN + CBAM, mean pool | 0.652 ± 0.022 | 0.615 ± 0.058 | 0.717 ± 0.062 | 0.795 ± 0.024 | 0.692 ± 0.034 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 386.0 | 251.0 | 98.8 | 262.2 |
| CNN + CBAM, mean pool | 391.8 | 245.2 | 102.0 | 259.0 |
