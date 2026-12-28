# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.656 ± 0.018 | 0.805 ± 0.038 | 0.605 ± 0.033 | 0.413 ± 0.013 | 0.546 ± 0.013 |
| CNN + ECA, mean pool | 0.639 ± 0.025 | 0.791 ± 0.071 | 0.586 ± 0.036 | 0.397 ± 0.023 | 0.528 ± 0.032 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 206.2 | 49.8 | 293.4 | 448.6 |
| CNN + ECA, mean pool | 202.4 | 53.6 | 307.0 | 435.0 |
