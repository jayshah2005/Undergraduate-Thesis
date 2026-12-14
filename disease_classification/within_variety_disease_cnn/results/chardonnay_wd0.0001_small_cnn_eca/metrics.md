# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.584 [0.556, 0.612] | 0.566 [0.525, 0.607] | 0.602 [0.562, 0.641] | 0.575 [0.545, 0.607] | 0.570 [0.538, 0.601] |
| CNN + ECA, mean pool | 0.548 [0.524, 0.572] | 0.623 [0.590, 0.648] | 0.477 [0.438, 0.516] | 0.531 [0.510, 0.554] | 0.574 [0.551, 0.593] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 69 | 53 | 51 | 77 |
| CNN + ECA, mean pool | 76 | 46 | 67 | 61 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.632 [0.584, 0.676] | 0.500 [0.409, 0.580] | 0.704 [0.648, 0.759] | 0.478 [0.413, 0.540] | 0.489 [0.418, 0.551] |
| CNN + ECA, mean pool | 0.572 [0.520, 0.620] | 0.477 [0.398, 0.557] | 0.623 [0.556, 0.685] | 0.408 [0.348, 0.464] | 0.440 [0.374, 0.500] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 44 | 44 | 48 | 114 |
| CNN + ECA, mean pool | 42 | 46 | 61 | 101 |
