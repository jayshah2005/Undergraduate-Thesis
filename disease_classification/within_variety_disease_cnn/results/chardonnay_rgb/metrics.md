# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.554 ± 0.012 | 0.439 ± 0.050 | 0.662 ± 0.055 | 0.555 ± 0.017 | 0.489 ± 0.030 |
| CNN, mean pool | 0.542 ± 0.022 | 0.492 ± 0.048 | 0.591 ± 0.062 | 0.535 ± 0.028 | 0.511 ± 0.027 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 53.6 | 68.4 | 43.2 | 84.8 |
| CNN, mean pool | 60.0 | 62.0 | 52.4 | 75.6 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy (mean ± SD) | sensitivity (mean ± SD) | specificity (mean ± SD) | precision (mean ± SD) | F1 (mean ± SD) |
|---|---|---|---|---|---|
| CNN, attention pool | 0.614 ± 0.020 | 0.491 ± 0.101 | 0.681 ± 0.070 | 0.456 ± 0.025 | 0.469 ± 0.053 |
| CNN, mean pool | 0.627 ± 0.015 | 0.543 ± 0.043 | 0.673 ± 0.037 | 0.475 ± 0.017 | 0.506 ± 0.019 |

**Confusion counts** (P ≥ 0.5, mean over seeds)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 43.2 | 44.8 | 51.6 | 110.4 |
| CNN, mean pool | 47.8 | 40.2 | 53.0 | 109.0 |
