# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.408 [0.364, 0.448] | 0.269 [0.192, 0.385] | 0.424 [0.375, 0.469] | 0.051 [0.036, 0.071] | 0.086 [0.061, 0.120] |
| CNN, mean pool | 0.484 [0.440, 0.528] | 0.423 [0.308, 0.538] | 0.491 [0.442, 0.540] | 0.088 [0.066, 0.112] | 0.146 [0.108, 0.184] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 7 | 19 | 129 | 95 |
| CNN, mean pool | 11 | 15 | 114 | 110 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.480 [0.440, 0.520] | 0.474 [0.422, 0.526] | 0.494 [0.429, 0.558] | 0.678 [0.639, 0.714] | 0.558 [0.510, 0.600] |
| CNN, mean pool | 0.496 [0.452, 0.536] | 0.503 [0.451, 0.549] | 0.481 [0.403, 0.558] | 0.685 [0.645, 0.723] | 0.580 [0.537, 0.617] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 82 | 91 | 39 | 38 |
| CNN, mean pool | 87 | 86 | 40 | 37 |
