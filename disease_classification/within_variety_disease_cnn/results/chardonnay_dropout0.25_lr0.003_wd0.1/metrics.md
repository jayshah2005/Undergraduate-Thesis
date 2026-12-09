# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.548 [0.524, 0.568] | 0.623 [0.590, 0.648] | 0.477 [0.445, 0.508] | 0.531 [0.511, 0.551] | 0.574 [0.552, 0.592] |
| CNN, mean pool | 0.524 [0.492, 0.556] | 0.582 [0.549, 0.615] | 0.469 [0.406, 0.523] | 0.511 [0.482, 0.542] | 0.544 [0.516, 0.571] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 76 | 46 | 67 | 61 |
| CNN, mean pool | 71 | 51 | 68 | 60 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.652 [0.608, 0.696] | 0.534 [0.455, 0.614] | 0.716 [0.660, 0.766] | 0.505 [0.448, 0.565] | 0.519 [0.456, 0.578] |
| CNN, mean pool | 0.652 [0.604, 0.700] | 0.432 [0.341, 0.523] | 0.772 [0.716, 0.827] | 0.507 [0.426, 0.592] | 0.466 [0.382, 0.541] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 47 | 41 | 46 | 116 |
| CNN, mean pool | 38 | 50 | 37 | 125 |
