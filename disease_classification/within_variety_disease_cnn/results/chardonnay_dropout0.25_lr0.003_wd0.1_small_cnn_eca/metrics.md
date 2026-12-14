# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.580 [0.552, 0.608] | 0.607 [0.566, 0.648] | 0.555 [0.508, 0.602] | 0.565 [0.536, 0.594] | 0.585 [0.554, 0.614] |
| CNN + ECA, mean pool | 0.572 [0.544, 0.604] | 0.574 [0.533, 0.615] | 0.570 [0.523, 0.610] | 0.560 [0.531, 0.592] | 0.567 [0.537, 0.598] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 74 | 48 | 57 | 71 |
| CNN + ECA, mean pool | 70 | 52 | 55 | 73 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.612 [0.564, 0.656] | 0.500 [0.409, 0.580] | 0.673 [0.617, 0.728] | 0.454 [0.392, 0.511] | 0.476 [0.404, 0.536] |
| CNN + ECA, mean pool | 0.596 [0.544, 0.644] | 0.466 [0.375, 0.545] | 0.667 [0.611, 0.722] | 0.432 [0.365, 0.495] | 0.448 [0.373, 0.516] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 44 | 44 | 53 | 109 |
| CNN + ECA, mean pool | 41 | 47 | 54 | 108 |
