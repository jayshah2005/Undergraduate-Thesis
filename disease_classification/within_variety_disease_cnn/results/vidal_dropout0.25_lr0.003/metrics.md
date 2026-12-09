# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.400 [0.368, 0.432] | 0.462 [0.346, 0.577] | 0.393 [0.362, 0.424] | 0.081 [0.065, 0.097] | 0.138 [0.109, 0.166] |
| CNN, mean pool | 0.388 [0.356, 0.420] | 0.462 [0.346, 0.577] | 0.379 [0.344, 0.411] | 0.079 [0.063, 0.095] | 0.136 [0.107, 0.163] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 12 | 14 | 136 | 88 |
| CNN, mean pool | 12 | 14 | 139 | 85 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.540 [0.488, 0.588] | 0.543 [0.486, 0.601] | 0.532 [0.442, 0.623] | 0.723 [0.677, 0.767] | 0.620 [0.571, 0.667] |
| CNN, mean pool | 0.508 [0.464, 0.548] | 0.491 [0.439, 0.543] | 0.545 [0.468, 0.623] | 0.708 [0.667, 0.750] | 0.580 [0.533, 0.623] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 94 | 79 | 36 | 41 |
| CNN, mean pool | 85 | 88 | 35 | 42 |
