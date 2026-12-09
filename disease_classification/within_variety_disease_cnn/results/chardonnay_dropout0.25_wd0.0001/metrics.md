# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.548 [0.524, 0.576] | 0.615 [0.582, 0.639] | 0.484 [0.445, 0.523] | 0.532 [0.510, 0.556] | 0.570 [0.546, 0.592] |
| CNN, mean pool | 0.588 [0.568, 0.608] | 0.508 [0.484, 0.541] | 0.664 [0.641, 0.688] | 0.590 [0.567, 0.613] | 0.546 [0.524, 0.571] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 75 | 47 | 66 | 62 |
| CNN, mean pool | 62 | 60 | 43 | 85 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.620 [0.564, 0.672] | 0.466 [0.375, 0.557] | 0.704 [0.636, 0.772] | 0.461 [0.386, 0.537] | 0.463 [0.383, 0.535] |
| CNN, mean pool | 0.568 [0.512, 0.624] | 0.477 [0.386, 0.557] | 0.617 [0.549, 0.685] | 0.404 [0.340, 0.467] | 0.438 [0.364, 0.505] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 41 | 47 | 48 | 114 |
| CNN, mean pool | 42 | 46 | 62 | 100 |
