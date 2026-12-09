# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.532 [0.508, 0.556] | 0.639 [0.615, 0.664] | 0.430 [0.391, 0.469] | 0.517 [0.497, 0.537] | 0.571 [0.551, 0.593] |
| CNN, mean pool | 0.572 [0.544, 0.600] | 0.566 [0.533, 0.598] | 0.578 [0.531, 0.625] | 0.561 [0.532, 0.592] | 0.563 [0.534, 0.591] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 78 | 44 | 73 | 55 |
| CNN, mean pool | 69 | 53 | 54 | 74 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.556 [0.516, 0.600] | 0.409 [0.318, 0.489] | 0.636 [0.586, 0.685] | 0.379 [0.319, 0.433] | 0.393 [0.324, 0.454] |
| CNN, mean pool | 0.652 [0.604, 0.700] | 0.443 [0.364, 0.523] | 0.765 [0.704, 0.821] | 0.506 [0.430, 0.585] | 0.473 [0.400, 0.544] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 36 | 52 | 59 | 103 |
| CNN, mean pool | 39 | 49 | 38 | 124 |
