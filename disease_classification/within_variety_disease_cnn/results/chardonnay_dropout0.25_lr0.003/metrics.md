# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.540 [0.520, 0.564] | 0.639 [0.623, 0.648] | 0.445 [0.406, 0.484] | 0.523 [0.506, 0.545] | 0.576 [0.561, 0.590] |
| CNN, mean pool | 0.552 [0.524, 0.584] | 0.590 [0.557, 0.623] | 0.516 [0.461, 0.562] | 0.537 [0.510, 0.568] | 0.562 [0.535, 0.589] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 78 | 44 | 71 | 57 |
| CNN, mean pool | 72 | 50 | 62 | 66 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.620 [0.572, 0.668] | 0.489 [0.409, 0.568] | 0.691 [0.630, 0.753] | 0.462 [0.400, 0.527] | 0.475 [0.407, 0.538] |
| CNN, mean pool | 0.660 [0.612, 0.708] | 0.455 [0.364, 0.545] | 0.772 [0.710, 0.827] | 0.519 [0.440, 0.603] | 0.485 [0.405, 0.558] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 43 | 45 | 50 | 112 |
| CNN, mean pool | 40 | 48 | 37 | 125 |
