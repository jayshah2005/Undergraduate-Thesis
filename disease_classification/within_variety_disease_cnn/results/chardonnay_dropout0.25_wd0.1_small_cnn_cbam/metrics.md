# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.576 [0.556, 0.592] | 0.492 [0.475, 0.516] | 0.656 [0.625, 0.688] | 0.577 [0.552, 0.600] | 0.531 [0.513, 0.551] |
| CNN + CBAM, mean pool | 0.568 [0.540, 0.592] | 0.500 [0.459, 0.541] | 0.633 [0.602, 0.664] | 0.565 [0.533, 0.593] | 0.530 [0.498, 0.562] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 60 | 62 | 44 | 84 |
| CNN + CBAM, mean pool | 61 | 61 | 47 | 81 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.576 [0.528, 0.624] | 0.523 [0.443, 0.602] | 0.605 [0.537, 0.667] | 0.418 [0.364, 0.473] | 0.465 [0.404, 0.521] |
| CNN + CBAM, mean pool | 0.512 [0.464, 0.560] | 0.545 [0.455, 0.625] | 0.494 [0.438, 0.549] | 0.369 [0.325, 0.412] | 0.440 [0.381, 0.493] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 46 | 42 | 64 | 98 |
| CNN + CBAM, mean pool | 48 | 40 | 82 | 80 |
