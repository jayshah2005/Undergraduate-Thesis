# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.556 [0.520, 0.592] | 0.541 [0.500, 0.590] | 0.570 [0.516, 0.625] | 0.545 [0.508, 0.584] | 0.543 [0.508, 0.581] |
| CNN + CBAM, mean pool | 0.564 [0.524, 0.604] | 0.533 [0.475, 0.582] | 0.594 [0.531, 0.656] | 0.556 [0.512, 0.600] | 0.544 [0.498, 0.585] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 66 | 56 | 55 | 73 |
| CNN + CBAM, mean pool | 65 | 57 | 52 | 76 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.576 [0.524, 0.628] | 0.523 [0.432, 0.602] | 0.605 [0.537, 0.673] | 0.418 [0.363, 0.474] | 0.465 [0.402, 0.522] |
| CNN + CBAM, mean pool | 0.616 [0.564, 0.664] | 0.545 [0.455, 0.636] | 0.654 [0.593, 0.716] | 0.462 [0.402, 0.520] | 0.500 [0.432, 0.562] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 46 | 42 | 64 | 98 |
| CNN + CBAM, mean pool | 48 | 40 | 56 | 106 |
