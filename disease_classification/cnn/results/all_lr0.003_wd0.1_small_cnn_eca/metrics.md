# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.647 ± 0.019 | 0.603 ± 0.040 | 0.727 ± 0.029 | 0.796 ± 0.013 | 0.685 ± 0.026 |
| CNN + ECA, mean pool | 0.651 ± 0.025 | 0.605 ± 0.064 | 0.732 ± 0.050 | 0.801 ± 0.016 | 0.687 ± 0.038 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 383.8 | 253.2 | 98.6 | 262.4 |
| CNN + ECA, mean pool | 385.4 | 251.6 | 96.6 | 264.4 |
