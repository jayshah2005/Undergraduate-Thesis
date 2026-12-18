# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.555 ± 0.021 | 0.590 ± 0.087 | 0.522 ± 0.103 | 0.543 ± 0.025 | 0.562 ± 0.035 |
| CNN + ECA, mean pool | 0.543 ± 0.016 | 0.557 ± 0.080 | 0.530 ± 0.082 | 0.532 ± 0.019 | 0.541 ± 0.037 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 72.0 | 50.0 | 61.2 | 66.8 |
| CNN + ECA, mean pool | 68.0 | 54.0 | 60.2 | 67.8 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.607 ± 0.035 | 0.418 ± 0.095 | 0.710 ± 0.095 | 0.445 ± 0.036 | 0.424 ± 0.049 |
| CNN + ECA, mean pool | 0.596 ± 0.052 | 0.411 ± 0.070 | 0.696 ± 0.091 | 0.429 ± 0.053 | 0.417 ± 0.051 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 36.8 | 51.2 | 47.0 | 115.0 |
| CNN + ECA, mean pool | 36.2 | 51.8 | 49.2 | 112.8 |
