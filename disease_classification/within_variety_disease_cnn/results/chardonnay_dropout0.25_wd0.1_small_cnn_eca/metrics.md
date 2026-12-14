# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.584 [0.552, 0.616] | 0.557 [0.516, 0.598] | 0.609 [0.555, 0.664] | 0.576 [0.541, 0.615] | 0.567 [0.533, 0.599] |
| CNN + ECA, mean pool | 0.556 [0.532, 0.580] | 0.607 [0.574, 0.639] | 0.508 [0.469, 0.547] | 0.540 [0.518, 0.565] | 0.571 [0.547, 0.595] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 68 | 54 | 50 | 78 |
| CNN + ECA, mean pool | 74 | 48 | 63 | 65 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.564 [0.512, 0.616] | 0.523 [0.443, 0.602] | 0.586 [0.525, 0.648] | 0.407 [0.353, 0.462] | 0.458 [0.394, 0.517] |
| CNN + ECA, mean pool | 0.592 [0.544, 0.636] | 0.500 [0.409, 0.580] | 0.642 [0.586, 0.698] | 0.431 [0.374, 0.486] | 0.463 [0.396, 0.524] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 46 | 42 | 67 | 95 |
| CNN + ECA, mean pool | 44 | 44 | 58 | 104 |
