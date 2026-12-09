# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.556 [0.536, 0.576] | 0.648 [0.648, 0.648] | 0.469 [0.430, 0.508] | 0.537 [0.520, 0.556] | 0.587 [0.577, 0.598] |
| CNN, mean pool | 0.568 [0.540, 0.596] | 0.525 [0.492, 0.557] | 0.609 [0.570, 0.648] | 0.561 [0.532, 0.591] | 0.542 [0.517, 0.570] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 79 | 43 | 68 | 60 |
| CNN, mean pool | 64 | 58 | 50 | 78 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.624 [0.576, 0.668] | 0.568 [0.489, 0.636] | 0.654 [0.593, 0.716] | 0.472 [0.417, 0.527] | 0.515 [0.455, 0.568] |
| CNN, mean pool | 0.620 [0.568, 0.672] | 0.443 [0.352, 0.534] | 0.716 [0.654, 0.778] | 0.459 [0.385, 0.537] | 0.451 [0.369, 0.523] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 50 | 38 | 56 | 106 |
| CNN, mean pool | 39 | 49 | 46 | 116 |
