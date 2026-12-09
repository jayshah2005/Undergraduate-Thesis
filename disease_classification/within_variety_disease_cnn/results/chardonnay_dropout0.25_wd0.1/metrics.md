# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.572 [0.540, 0.600] | 0.533 [0.492, 0.574] | 0.609 [0.562, 0.648] | 0.565 [0.531, 0.598] | 0.549 [0.513, 0.583] |
| CNN, mean pool | 0.556 [0.520, 0.588] | 0.590 [0.549, 0.631] | 0.523 [0.469, 0.578] | 0.541 [0.507, 0.576] | 0.565 [0.534, 0.595] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 65 | 57 | 50 | 78 |
| CNN, mean pool | 72 | 50 | 61 | 67 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.620 [0.572, 0.668] | 0.409 [0.318, 0.500] | 0.735 [0.673, 0.796] | 0.456 [0.379, 0.532] | 0.431 [0.349, 0.503] |
| CNN, mean pool | 0.560 [0.504, 0.616] | 0.477 [0.386, 0.568] | 0.605 [0.537, 0.673] | 0.396 [0.336, 0.460] | 0.433 [0.361, 0.500] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 36 | 52 | 43 | 119 |
| CNN, mean pool | 42 | 46 | 64 | 98 |
