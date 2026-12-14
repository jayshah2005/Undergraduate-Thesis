# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.560 [0.520, 0.600] | 0.410 [0.352, 0.475] | 0.703 [0.656, 0.750] | 0.568 [0.512, 0.622] | 0.476 [0.416, 0.532] |
| CNN, mean pool | 0.556 [0.504, 0.604] | 0.443 [0.369, 0.516] | 0.664 [0.594, 0.727] | 0.557 [0.491, 0.620] | 0.493 [0.423, 0.558] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 50 | 72 | 38 | 90 |
| CNN, mean pool | 54 | 68 | 43 | 85 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.624 [0.568, 0.680] | 0.455 [0.364, 0.557] | 0.716 [0.648, 0.784] | 0.465 [0.385, 0.547] | 0.460 [0.377, 0.541] |
| CNN, mean pool | 0.604 [0.548, 0.660] | 0.477 [0.386, 0.568] | 0.673 [0.599, 0.741] | 0.442 [0.371, 0.516] | 0.459 [0.381, 0.533] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 40 | 48 | 46 | 116 |
| CNN, mean pool | 42 | 46 | 53 | 109 |
