# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.580 [0.540, 0.616] | 0.434 [0.377, 0.492] | 0.719 [0.664, 0.773] | 0.596 [0.541, 0.648] | 0.502 [0.452, 0.550] |
| CNN, mean pool | 0.540 [0.500, 0.584] | 0.467 [0.410, 0.533] | 0.609 [0.547, 0.672] | 0.533 [0.484, 0.584] | 0.498 [0.446, 0.549] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 53 | 69 | 36 | 92 |
| CNN, mean pool | 57 | 65 | 50 | 78 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.644 [0.588, 0.696] | 0.489 [0.398, 0.591] | 0.728 [0.667, 0.790] | 0.494 [0.414, 0.570] | 0.491 [0.409, 0.570] |
| CNN, mean pool | 0.648 [0.592, 0.700] | 0.534 [0.443, 0.625] | 0.710 [0.642, 0.778] | 0.500 [0.429, 0.576] | 0.516 [0.437, 0.592] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 43 | 45 | 44 | 118 |
| CNN, mean pool | 47 | 41 | 47 | 115 |
