# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.635 ± 0.039 | 0.773 ± 0.099 | 0.587 ± 0.083 | 0.395 ± 0.025 | 0.520 ± 0.020 |
| CNN, mean pool | 0.629 ± 0.019 | 0.809 ± 0.050 | 0.567 ± 0.040 | 0.392 ± 0.011 | 0.528 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 197.8 | 58.2 | 306.2 | 435.8 |
| CNN, mean pool | 207.0 | 49.0 | 321.4 | 420.6 |
