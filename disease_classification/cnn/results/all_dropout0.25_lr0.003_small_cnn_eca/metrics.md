# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.635 ± 0.024 | 0.572 ± 0.055 | 0.746 ± 0.035 | 0.800 ± 0.010 | 0.666 ± 0.036 |
| CNN + ECA, mean pool | 0.661 ± 0.018 | 0.632 ± 0.056 | 0.710 ± 0.050 | 0.795 ± 0.015 | 0.703 ± 0.031 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 364.4 | 272.6 | 91.6 | 269.4 |
| CNN + ECA, mean pool | 402.8 | 234.2 | 104.6 | 256.4 |
