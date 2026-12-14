# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.588 [0.548, 0.624] | 0.434 [0.377, 0.492] | 0.734 [0.680, 0.781] | 0.609 [0.556, 0.667] | 0.507 [0.454, 0.558] |
| CNN, mean pool | 0.560 [0.512, 0.608] | 0.402 [0.336, 0.467] | 0.711 [0.648, 0.773] | 0.570 [0.500, 0.639] | 0.471 [0.404, 0.536] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 53 | 69 | 34 | 94 |
| CNN, mean pool | 49 | 73 | 37 | 91 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.644 [0.584, 0.696] | 0.489 [0.398, 0.580] | 0.728 [0.660, 0.796] | 0.494 [0.413, 0.575] | 0.491 [0.412, 0.567] |
| CNN, mean pool | 0.624 [0.568, 0.676] | 0.500 [0.409, 0.591] | 0.691 [0.623, 0.759] | 0.468 [0.396, 0.539] | 0.484 [0.407, 0.556] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 43 | 45 | 44 | 118 |
| CNN, mean pool | 44 | 44 | 50 | 112 |
