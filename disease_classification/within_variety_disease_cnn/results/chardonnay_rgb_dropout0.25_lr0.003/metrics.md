# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.568 [0.528, 0.604] | 0.533 [0.475, 0.582] | 0.602 [0.547, 0.656] | 0.560 [0.517, 0.602] | 0.546 [0.502, 0.587] |
| CNN, mean pool | 0.552 [0.512, 0.592] | 0.533 [0.475, 0.582] | 0.570 [0.516, 0.625] | 0.542 [0.500, 0.583] | 0.537 [0.490, 0.577] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 65 | 57 | 51 | 77 |
| CNN, mean pool | 65 | 57 | 55 | 73 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.632 [0.584, 0.676] | 0.557 [0.477, 0.636] | 0.673 [0.611, 0.728] | 0.480 [0.425, 0.538] | 0.516 [0.455, 0.574] |
| CNN, mean pool | 0.648 [0.596, 0.696] | 0.545 [0.455, 0.636] | 0.704 [0.636, 0.765] | 0.500 [0.432, 0.568] | 0.522 [0.453, 0.589] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 49 | 39 | 53 | 109 |
| CNN, mean pool | 48 | 40 | 48 | 114 |
