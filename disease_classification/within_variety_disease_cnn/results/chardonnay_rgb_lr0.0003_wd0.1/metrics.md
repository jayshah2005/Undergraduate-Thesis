# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.576 [0.540, 0.612] | 0.410 [0.352, 0.467] | 0.734 [0.688, 0.781] | 0.595 [0.542, 0.652] | 0.485 [0.435, 0.538] |
| CNN, mean pool | 0.524 [0.476, 0.576] | 0.393 [0.320, 0.467] | 0.648 [0.586, 0.719] | 0.516 [0.452, 0.585] | 0.447 [0.378, 0.511] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 50 | 72 | 34 | 94 |
| CNN, mean pool | 48 | 74 | 45 | 83 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.640 [0.580, 0.692] | 0.500 [0.409, 0.591] | 0.716 [0.642, 0.784] | 0.489 [0.409, 0.570] | 0.494 [0.414, 0.571] |
| CNN, mean pool | 0.624 [0.564, 0.676] | 0.489 [0.398, 0.580] | 0.698 [0.630, 0.765] | 0.467 [0.392, 0.542] | 0.478 [0.400, 0.551] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 44 | 44 | 46 | 116 |
| CNN, mean pool | 43 | 45 | 49 | 113 |
