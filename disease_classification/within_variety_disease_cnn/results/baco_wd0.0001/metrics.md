# Disease CNN: CNN, Baco, 204 bands: every metric

## Leafroll, Baco (107 + / 141 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.512 [0.472, 0.548] | 0.664 [0.607, 0.720] | 0.397 [0.340, 0.454] | 0.455 [0.425, 0.484] | 0.540 [0.504, 0.575] |
| CNN, mean pool | 0.484 [0.452, 0.520] | 0.710 [0.664, 0.757] | 0.312 [0.262, 0.362] | 0.439 [0.417, 0.463] | 0.543 [0.514, 0.572] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 71 | 36 | 85 | 56 |
| CNN, mean pool | 76 | 31 | 97 | 44 |

## Red blotch, Baco (135 + / 113 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.492 [0.452, 0.532] | 0.444 [0.385, 0.504] | 0.549 [0.495, 0.611] | 0.541 [0.495, 0.585] | 0.488 [0.439, 0.535] |
| CNN, mean pool | 0.488 [0.444, 0.532] | 0.304 [0.244, 0.363] | 0.708 [0.637, 0.779] | 0.554 [0.480, 0.634] | 0.392 [0.332, 0.453] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 60 | 75 | 51 | 62 |
| CNN, mean pool | 41 | 94 | 33 | 80 |
