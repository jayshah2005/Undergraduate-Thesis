# Disease CNN: CNN, Baco, RGB: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.431 [0.395, 0.468] | 0.383 [0.327, 0.439] | 0.468 [0.426, 0.511] | 0.353 [0.313, 0.392] | 0.368 [0.320, 0.413] |
| CNN, mean pool | 0.427 [0.391, 0.464] | 0.168 [0.112, 0.224] | 0.624 [0.567, 0.674] | 0.254 [0.186, 0.320] | 0.202 [0.142, 0.264] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 41 | 66 | 75 | 66 |
| CNN, mean pool | 18 | 89 | 53 | 88 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.520 [0.476, 0.569] | 0.348 [0.289, 0.407] | 0.726 [0.655, 0.796] | 0.603 [0.531, 0.680] | 0.441 [0.382, 0.502] |
| CNN, mean pool | 0.532 [0.488, 0.581] | 0.341 [0.274, 0.407] | 0.761 [0.699, 0.832] | 0.630 [0.554, 0.714] | 0.442 [0.374, 0.509] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 47 | 88 | 31 | 82 |
| CNN, mean pool | 46 | 89 | 27 | 86 |
