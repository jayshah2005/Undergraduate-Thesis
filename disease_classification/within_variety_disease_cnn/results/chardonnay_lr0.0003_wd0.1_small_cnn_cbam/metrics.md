# Disease CNN: CNN + CBAM, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.564 [0.532, 0.592] | 0.492 [0.451, 0.533] | 0.633 [0.594, 0.672] | 0.561 [0.525, 0.596] | 0.524 [0.487, 0.559] |
| CNN + CBAM, mean pool | 0.536 [0.504, 0.568] | 0.492 [0.451, 0.525] | 0.578 [0.523, 0.625] | 0.526 [0.491, 0.561] | 0.508 [0.475, 0.540] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 60 | 62 | 47 | 81 |
| CNN + CBAM, mean pool | 60 | 62 | 54 | 74 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + CBAM, attention pool | 0.612 [0.560, 0.660] | 0.534 [0.455, 0.614] | 0.654 [0.593, 0.722] | 0.456 [0.398, 0.515] | 0.492 [0.428, 0.552] |
| CNN + CBAM, mean pool | 0.616 [0.564, 0.668] | 0.523 [0.443, 0.602] | 0.667 [0.605, 0.735] | 0.460 [0.396, 0.526] | 0.489 [0.422, 0.551] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + CBAM, attention pool | 47 | 41 | 56 | 106 |
| CNN + CBAM, mean pool | 46 | 42 | 54 | 108 |
