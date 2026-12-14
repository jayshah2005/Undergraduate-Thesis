# Disease CNN: CNN + ECA, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.569 [0.540, 0.597] | 0.664 [0.617, 0.710] | 0.496 [0.468, 0.532] | 0.500 [0.476, 0.524] | 0.570 [0.539, 0.599] |
| CNN + ECA, mean pool | 0.569 [0.540, 0.597] | 0.598 [0.551, 0.654] | 0.546 [0.511, 0.582] | 0.500 [0.472, 0.528] | 0.545 [0.509, 0.581] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 71 | 36 | 71 | 70 |
| CNN + ECA, mean pool | 64 | 43 | 64 | 77 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.496 [0.444, 0.548] | 0.393 [0.326, 0.459] | 0.619 [0.540, 0.699] | 0.552 [0.484, 0.621] | 0.459 [0.391, 0.521] |
| CNN + ECA, mean pool | 0.472 [0.423, 0.520] | 0.333 [0.274, 0.400] | 0.637 [0.558, 0.717] | 0.523 [0.452, 0.595] | 0.407 [0.342, 0.471] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 53 | 82 | 43 | 70 |
| CNN + ECA, mean pool | 45 | 90 | 41 | 72 |
