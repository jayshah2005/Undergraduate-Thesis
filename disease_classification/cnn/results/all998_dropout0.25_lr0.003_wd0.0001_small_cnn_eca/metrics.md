# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.635 ± 0.015 | 0.814 ± 0.050 | 0.574 ± 0.020 | 0.397 ± 0.014 | 0.534 ± 0.022 |
| CNN + ECA, mean pool | 0.643 ± 0.030 | 0.771 ± 0.065 | 0.599 ± 0.054 | 0.400 ± 0.023 | 0.526 ± 0.023 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 208.4 | 47.6 | 316.2 | 425.8 |
| CNN + ECA, mean pool | 197.4 | 58.6 | 297.6 | 444.4 |
