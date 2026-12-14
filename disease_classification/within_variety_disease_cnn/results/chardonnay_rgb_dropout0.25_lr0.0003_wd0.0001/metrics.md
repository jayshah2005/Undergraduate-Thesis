# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.552 [0.512, 0.588] | 0.402 [0.336, 0.467] | 0.695 [0.648, 0.742] | 0.557 [0.500, 0.608] | 0.467 [0.406, 0.521] |
| CNN, mean pool | 0.564 [0.512, 0.612] | 0.426 [0.344, 0.508] | 0.695 [0.625, 0.758] | 0.571 [0.500, 0.641] | 0.488 [0.415, 0.556] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 49 | 73 | 39 | 89 |
| CNN, mean pool | 52 | 70 | 39 | 89 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.600 [0.544, 0.656] | 0.455 [0.364, 0.557] | 0.679 [0.605, 0.747] | 0.435 [0.360, 0.513] | 0.444 [0.365, 0.522] |
| CNN, mean pool | 0.608 [0.548, 0.664] | 0.500 [0.409, 0.591] | 0.667 [0.593, 0.741] | 0.449 [0.379, 0.520] | 0.473 [0.396, 0.544] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 40 | 48 | 52 | 110 |
| CNN, mean pool | 44 | 44 | 54 | 108 |
