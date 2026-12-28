# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.651 ± 0.024 | 0.809 ± 0.063 | 0.596 ± 0.047 | 0.409 ± 0.018 | 0.543 ± 0.019 |
| CNN + ECA, mean pool | 0.651 ± 0.025 | 0.757 ± 0.050 | 0.614 ± 0.029 | 0.404 ± 0.024 | 0.527 ± 0.030 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 207.0 | 49.0 | 299.6 | 442.4 |
| CNN + ECA, mean pool | 193.8 | 62.2 | 286.2 | 455.8 |
