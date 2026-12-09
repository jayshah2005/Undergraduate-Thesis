# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.540 [0.508, 0.572] | 0.598 [0.557, 0.631] | 0.484 [0.438, 0.531] | 0.525 [0.497, 0.555] | 0.559 [0.529, 0.586] |
| CNN, mean pool | 0.552 [0.532, 0.572] | 0.639 [0.623, 0.648] | 0.469 [0.430, 0.508] | 0.534 [0.517, 0.553] | 0.582 [0.567, 0.596] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 73 | 49 | 66 | 62 |
| CNN, mean pool | 78 | 44 | 68 | 60 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.604 [0.552, 0.656] | 0.398 [0.295, 0.489] | 0.716 [0.654, 0.778] | 0.432 [0.350, 0.513] | 0.414 [0.327, 0.491] |
| CNN, mean pool | 0.656 [0.604, 0.704] | 0.398 [0.307, 0.489] | 0.796 [0.741, 0.852] | 0.515 [0.423, 0.606] | 0.449 [0.360, 0.528] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 35 | 53 | 46 | 116 |
| CNN, mean pool | 35 | 53 | 33 | 129 |
