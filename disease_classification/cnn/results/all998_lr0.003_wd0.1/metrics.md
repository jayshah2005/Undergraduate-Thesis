# Disease CNN: CNN, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.633 ± 0.026 | 0.812 ± 0.104 | 0.571 ± 0.065 | 0.396 ± 0.014 | 0.530 ± 0.025 |
| CNN, mean pool | 0.642 ± 0.025 | 0.784 ± 0.053 | 0.593 ± 0.025 | 0.399 ± 0.024 | 0.529 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 208.0 | 48.0 | 318.6 | 423.4 |
| CNN, mean pool | 200.8 | 55.2 | 302.2 | 439.8 |
