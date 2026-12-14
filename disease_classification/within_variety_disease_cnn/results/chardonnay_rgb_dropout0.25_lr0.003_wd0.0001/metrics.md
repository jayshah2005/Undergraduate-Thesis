# Disease CNN: CNN, Chardonnay, RGB: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.568 [0.532, 0.604] | 0.541 [0.492, 0.590] | 0.594 [0.539, 0.648] | 0.559 [0.522, 0.598] | 0.550 [0.510, 0.588] |
| CNN, mean pool | 0.560 [0.520, 0.600] | 0.443 [0.377, 0.500] | 0.672 [0.617, 0.727] | 0.562 [0.510, 0.612] | 0.495 [0.439, 0.546] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 66 | 56 | 52 | 76 |
| CNN, mean pool | 54 | 68 | 42 | 86 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.636 [0.588, 0.680] | 0.557 [0.489, 0.636] | 0.679 [0.617, 0.735] | 0.485 [0.430, 0.543] | 0.519 [0.458, 0.579] |
| CNN, mean pool | 0.656 [0.604, 0.708] | 0.534 [0.443, 0.625] | 0.722 [0.660, 0.784] | 0.511 [0.439, 0.584] | 0.522 [0.449, 0.594] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 49 | 39 | 52 | 110 |
| CNN, mean pool | 47 | 41 | 45 | 117 |
