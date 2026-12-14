# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.588 [0.548, 0.624] | 0.434 [0.377, 0.492] | 0.734 [0.680, 0.781] | 0.609 [0.556, 0.667] | 0.507 [0.454, 0.558] |
| CNN, mean pool | 0.548 [0.504, 0.596] | 0.434 [0.361, 0.500] | 0.656 [0.594, 0.719] | 0.546 [0.489, 0.609] | 0.484 [0.421, 0.545] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 53 | 69 | 34 | 94 |
| CNN, mean pool | 53 | 69 | 44 | 84 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.644 [0.588, 0.696] | 0.477 [0.386, 0.568] | 0.735 [0.667, 0.802] | 0.494 [0.413, 0.577] | 0.486 [0.400, 0.565] |
| CNN, mean pool | 0.616 [0.560, 0.668] | 0.500 [0.409, 0.591] | 0.679 [0.611, 0.747] | 0.458 [0.386, 0.530] | 0.478 [0.402, 0.551] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 42 | 46 | 43 | 119 |
| CNN, mean pool | 44 | 44 | 52 | 110 |
