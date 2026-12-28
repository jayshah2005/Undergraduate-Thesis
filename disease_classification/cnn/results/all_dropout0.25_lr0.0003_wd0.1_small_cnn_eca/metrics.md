# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.662 ± 0.010 | 0.624 ± 0.016 | 0.730 ± 0.021 | 0.803 ± 0.011 | 0.702 ± 0.011 |
| CNN + ECA, mean pool | 0.663 ± 0.009 | 0.624 ± 0.040 | 0.732 ± 0.050 | 0.806 ± 0.020 | 0.702 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 397.2 | 239.8 | 97.6 | 263.4 |
| CNN + ECA, mean pool | 397.6 | 239.4 | 96.8 | 264.2 |
