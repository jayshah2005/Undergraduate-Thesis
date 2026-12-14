# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.504 [0.456, 0.556] | 0.346 [0.231, 0.462] | 0.522 [0.469, 0.576] | 0.078 [0.053, 0.102] | 0.127 [0.086, 0.164] |
| CNN + ECA, mean pool | 0.524 [0.476, 0.568] | 0.346 [0.231, 0.462] | 0.545 [0.496, 0.594] | 0.081 [0.056, 0.109] | 0.131 [0.090, 0.176] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 9 | 17 | 107 | 117 |
| CNN + ECA, mean pool | 9 | 17 | 102 | 122 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.492 [0.452, 0.528] | 0.480 [0.434, 0.520] | 0.519 [0.442, 0.597] | 0.692 [0.653, 0.730] | 0.567 [0.528, 0.602] |
| CNN + ECA, mean pool | 0.532 [0.488, 0.576] | 0.543 [0.491, 0.595] | 0.506 [0.429, 0.584] | 0.712 [0.675, 0.748] | 0.616 [0.571, 0.658] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 83 | 90 | 37 | 40 |
| CNN + ECA, mean pool | 94 | 79 | 38 | 39 |
