# Disease CNN: CNN + ECA, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.560 [0.540, 0.584] | 0.639 [0.623, 0.648] | 0.484 [0.445, 0.523] | 0.542 [0.523, 0.564] | 0.586 [0.571, 0.601] |
| CNN + ECA, mean pool | 0.548 [0.516, 0.580] | 0.590 [0.549, 0.623] | 0.508 [0.453, 0.562] | 0.533 [0.503, 0.565] | 0.560 [0.529, 0.589] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 78 | 44 | 66 | 62 |
| CNN + ECA, mean pool | 72 | 50 | 63 | 65 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.628 [0.576, 0.676] | 0.375 [0.284, 0.466] | 0.765 [0.704, 0.821] | 0.465 [0.377, 0.554] | 0.415 [0.327, 0.494] |
| CNN + ECA, mean pool | 0.468 [0.424, 0.512] | 0.534 [0.455, 0.614] | 0.432 [0.383, 0.488] | 0.338 [0.298, 0.377] | 0.414 [0.360, 0.464] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 33 | 55 | 38 | 124 |
| CNN + ECA, mean pool | 47 | 41 | 92 | 70 |
