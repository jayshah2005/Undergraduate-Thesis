# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.569 [0.540, 0.597] | 0.561 [0.514, 0.617] | 0.574 [0.539, 0.603] | 0.500 [0.471, 0.529] | 0.529 [0.495, 0.566] |
| CNN + ECA, mean pool | 0.569 [0.569, 0.569] | 0.467 [0.467, 0.467] | 0.645 [0.645, 0.645] | 0.500 [0.500, 0.500] | 0.483 [0.483, 0.483] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 60 | 47 | 60 | 81 |
| CNN + ECA, mean pool | 50 | 57 | 50 | 91 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.528 [0.472, 0.581] | 0.430 [0.356, 0.511] | 0.646 [0.566, 0.726] | 0.592 [0.521, 0.663] | 0.498 [0.424, 0.565] |
| CNN + ECA, mean pool | 0.512 [0.460, 0.565] | 0.356 [0.281, 0.430] | 0.699 [0.619, 0.779] | 0.585 [0.506, 0.667] | 0.442 [0.369, 0.514] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 58 | 77 | 40 | 73 |
| CNN + ECA, mean pool | 48 | 87 | 34 | 79 |
