# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.629 ± 0.027 | 0.829 ± 0.018 | 0.560 ± 0.042 | 0.395 ± 0.019 | 0.534 ± 0.014 |
| CNN + ECA, mean pool | 0.643 ± 0.031 | 0.780 ± 0.043 | 0.596 ± 0.052 | 0.401 ± 0.021 | 0.529 ± 0.016 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 212.2 | 43.8 | 326.6 | 415.4 |
| CNN + ECA, mean pool | 199.6 | 56.4 | 299.4 | 442.6 |
