# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.568 [0.544, 0.592] | 0.500 [0.475, 0.533] | 0.633 [0.586, 0.672] | 0.565 [0.535, 0.596] | 0.530 [0.509, 0.557] |
| CNN + CBAM, mean pool | 0.552 [0.524, 0.580] | 0.533 [0.500, 0.566] | 0.570 [0.523, 0.617] | 0.542 [0.512, 0.571] | 0.537 [0.510, 0.566] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 61 | 61 | 47 | 81 |
| CNN + CBAM, mean pool | 65 | 57 | 55 | 73 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.628 [0.576, 0.680] | 0.466 [0.375, 0.557] | 0.716 [0.654, 0.778] | 0.471 [0.398, 0.548] | 0.469 [0.391, 0.541] |
| CNN + CBAM, mean pool | 0.636 [0.584, 0.688] | 0.511 [0.432, 0.591] | 0.704 [0.642, 0.765] | 0.484 [0.418, 0.557] | 0.497 [0.430, 0.562] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 41 | 47 | 46 | 116 |
| CNN + CBAM, mean pool | 45 | 43 | 48 | 114 |
