# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Leafroll, pooled, all 998 leaves (256 + / 742 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.649 ± 0.030 | 0.805 ± 0.046 | 0.596 ± 0.036 | 0.408 ± 0.026 | 0.541 ± 0.031 |
| CNN + ECA, mean pool | 0.652 ± 0.009 | 0.816 ± 0.042 | 0.595 ± 0.025 | 0.410 ± 0.006 | 0.545 ± 0.010 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 206.2 | 49.8 | 300.0 | 442.0 |
| CNN + ECA, mean pool | 208.8 | 47.2 | 300.6 | 441.4 |
