# Disease CNN: CNN + ECA, all 998 leaves, 204 bands: every metric

## Red blotch, pooled, all 998 leaves (637 + / 361 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.652 ± 0.017 | 0.615 ± 0.034 | 0.716 ± 0.014 | 0.793 ± 0.003 | 0.692 ± 0.021 |
| CNN + ECA, mean pool | 0.649 ± 0.028 | 0.588 ± 0.061 | 0.757 ± 0.034 | 0.811 ± 0.008 | 0.680 ± 0.040 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 392.0 | 245.0 | 102.6 | 258.4 |
| CNN + ECA, mean pool | 374.8 | 262.2 | 87.8 | 273.2 |
