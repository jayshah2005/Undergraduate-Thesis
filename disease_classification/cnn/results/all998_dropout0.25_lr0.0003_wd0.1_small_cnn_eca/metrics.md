# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.641 ± 0.010 | 0.800 ± 0.062 | 0.587 ± 0.023 | 0.400 ± 0.011 | 0.533 ± 0.022 |
| CNN + ECA, mean pool | 0.654 ± 0.021 | 0.778 ± 0.037 | 0.611 ± 0.024 | 0.408 ± 0.019 | 0.536 ± 0.024 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 204.8 | 51.2 | 306.8 | 435.2 |
| CNN + ECA, mean pool | 199.2 | 56.8 | 288.8 | 453.2 |
