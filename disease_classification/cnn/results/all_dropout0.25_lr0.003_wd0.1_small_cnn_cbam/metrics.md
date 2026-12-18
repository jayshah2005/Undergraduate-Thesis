# Disease CNN: CNN + CBAM, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.660 ± 0.023 | 0.659 ± 0.054 | 0.661 ± 0.055 | 0.775 ± 0.021 | 0.711 ± 0.028 |
| CNN + CBAM, mean pool | 0.654 ± 0.023 | 0.621 ± 0.053 | 0.712 ± 0.034 | 0.792 ± 0.008 | 0.695 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 419.6 | 217.4 | 122.2 | 238.8 |
| CNN + CBAM, mean pool | 395.4 | 241.6 | 104.0 | 257.0 |
