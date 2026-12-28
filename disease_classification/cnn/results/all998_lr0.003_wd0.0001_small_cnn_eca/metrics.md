# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.653 ± 0.006 | 0.773 ± 0.040 | 0.612 ± 0.011 | 0.407 ± 0.008 | 0.533 ± 0.016 |
| CNN + ECA, mean pool | 0.646 ± 0.021 | 0.821 ± 0.034 | 0.585 ± 0.022 | 0.406 ± 0.019 | 0.543 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 197.8 | 58.2 | 288.2 | 453.8 |
| CNN + ECA, mean pool | 210.2 | 45.8 | 307.6 | 434.4 |
