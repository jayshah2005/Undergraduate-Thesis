# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.569 [0.556, 0.581] | 0.467 [0.467, 0.467] | 0.645 [0.624, 0.667] | 0.500 [0.485, 0.515] | 0.483 [0.476, 0.490] |
| CNN, mean pool | 0.528 [0.492, 0.569] | 0.383 [0.327, 0.449] | 0.638 [0.596, 0.681] | 0.446 [0.394, 0.500] | 0.412 [0.356, 0.471] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 50 | 57 | 50 | 91 |
| CNN, mean pool | 41 | 66 | 51 | 90 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.508 [0.468, 0.552] | 0.348 [0.296, 0.400] | 0.699 [0.637, 0.770] | 0.580 [0.519, 0.650] | 0.435 [0.383, 0.488] |
| CNN, mean pool | 0.504 [0.460, 0.552] | 0.385 [0.326, 0.444] | 0.646 [0.584, 0.717] | 0.565 [0.505, 0.630] | 0.458 [0.398, 0.513] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 47 | 88 | 34 | 79 |
| CNN, mean pool | 52 | 83 | 40 | 73 |
