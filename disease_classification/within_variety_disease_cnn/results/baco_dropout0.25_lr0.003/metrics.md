# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.585 [0.560, 0.613] | 0.533 [0.495, 0.579] | 0.624 [0.589, 0.660] | 0.518 [0.491, 0.548] | 0.525 [0.495, 0.560] |
| CNN, mean pool | 0.585 [0.573, 0.601] | 0.505 [0.477, 0.542] | 0.645 [0.645, 0.645] | 0.519 [0.505, 0.537] | 0.512 [0.490, 0.540] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 57 | 50 | 53 | 88 |
| CNN, mean pool | 54 | 53 | 50 | 91 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.496 [0.444, 0.544] | 0.504 [0.437, 0.578] | 0.487 [0.416, 0.558] | 0.540 [0.488, 0.588] | 0.521 [0.464, 0.577] |
| CNN, mean pool | 0.488 [0.440, 0.536] | 0.370 [0.304, 0.437] | 0.628 [0.549, 0.699] | 0.543 [0.477, 0.609] | 0.441 [0.376, 0.502] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 68 | 67 | 58 | 55 |
| CNN, mean pool | 50 | 85 | 42 | 71 |
