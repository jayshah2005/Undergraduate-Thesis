# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.532 [0.512, 0.552] | 0.623 [0.598, 0.648] | 0.445 [0.414, 0.477] | 0.517 [0.500, 0.534] | 0.565 [0.545, 0.582] |
| CNN, mean pool | 0.552 [0.536, 0.568] | 0.648 [0.648, 0.648] | 0.461 [0.430, 0.492] | 0.534 [0.520, 0.549] | 0.585 [0.577, 0.594] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 76 | 46 | 71 | 57 |
| CNN, mean pool | 79 | 43 | 69 | 59 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.624 [0.572, 0.676] | 0.420 [0.330, 0.511] | 0.735 [0.673, 0.796] | 0.463 [0.384, 0.542] | 0.440 [0.357, 0.515] |
| CNN, mean pool | 0.608 [0.556, 0.656] | 0.398 [0.295, 0.489] | 0.722 [0.660, 0.784] | 0.438 [0.356, 0.515] | 0.417 [0.331, 0.494] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 37 | 51 | 43 | 119 |
| CNN, mean pool | 35 | 53 | 45 | 117 |
