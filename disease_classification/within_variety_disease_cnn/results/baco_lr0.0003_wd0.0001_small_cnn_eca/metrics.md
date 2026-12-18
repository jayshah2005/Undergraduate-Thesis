# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.538 ± 0.063 | 0.516 ± 0.121 | 0.555 ± 0.132 | 0.471 ± 0.059 | 0.487 ± 0.071 |
| CNN + ECA, mean pool | 0.579 ± 0.012 | 0.572 ± 0.127 | 0.584 ± 0.087 | 0.510 ± 0.010 | 0.535 ± 0.058 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 55.2 | 51.8 | 62.8 | 78.2 |
| CNN + ECA, mean pool | 61.2 | 45.8 | 58.6 | 82.4 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.498 ± 0.034 | 0.526 ± 0.240 | 0.464 ± 0.247 | 0.541 ± 0.023 | 0.506 ± 0.150 |
| CNN + ECA, mean pool | 0.517 ± 0.026 | 0.436 ± 0.171 | 0.614 ± 0.154 | 0.575 ± 0.021 | 0.481 ± 0.106 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 71.0 | 64.0 | 60.6 | 52.4 |
| CNN + ECA, mean pool | 58.8 | 76.2 | 43.6 | 69.4 |
