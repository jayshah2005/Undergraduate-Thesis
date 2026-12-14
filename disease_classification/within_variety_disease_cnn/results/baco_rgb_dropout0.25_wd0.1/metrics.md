# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.512 [0.476, 0.548] | 0.402 [0.346, 0.467] | 0.596 [0.546, 0.645] | 0.430 [0.385, 0.477] | 0.415 [0.365, 0.465] |
| CNN, mean pool | 0.419 [0.375, 0.468] | 0.355 [0.299, 0.421] | 0.468 [0.404, 0.532] | 0.336 [0.289, 0.387] | 0.345 [0.295, 0.402] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 43 | 64 | 57 | 84 |
| CNN, mean pool | 38 | 69 | 75 | 66 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.496 [0.456, 0.540] | 0.356 [0.304, 0.415] | 0.664 [0.593, 0.735] | 0.558 [0.500, 0.623] | 0.434 [0.381, 0.491] |
| CNN, mean pool | 0.520 [0.476, 0.565] | 0.296 [0.237, 0.363] | 0.788 [0.726, 0.850] | 0.625 [0.544, 0.712] | 0.402 [0.339, 0.468] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 48 | 87 | 38 | 75 |
| CNN, mean pool | 40 | 95 | 24 | 89 |
