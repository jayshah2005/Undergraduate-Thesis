# Disease CNN: CNN, Chardonnay, 204 bands: every metric

## Leafroll, Chardonnay (122 + / 128 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.544 [0.512, 0.576] | 0.566 [0.533, 0.598] | 0.523 [0.469, 0.578] | 0.531 [0.500, 0.566] | 0.548 [0.519, 0.577] |
| CNN, mean pool | 0.560 [0.532, 0.588] | 0.607 [0.574, 0.639] | 0.516 [0.469, 0.562] | 0.544 [0.518, 0.573] | 0.574 [0.546, 0.601] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 69 | 53 | 61 | 67 |
| CNN, mean pool | 74 | 48 | 62 | 66 |

## Red blotch, Chardonnay (88 + / 162 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.620 [0.576, 0.664] | 0.330 [0.239, 0.409] | 0.778 [0.728, 0.827] | 0.446 [0.359, 0.534] | 0.379 [0.292, 0.459] |
| CNN, mean pool | 0.600 [0.552, 0.648] | 0.341 [0.250, 0.432] | 0.741 [0.685, 0.796] | 0.417 [0.333, 0.500] | 0.375 [0.289, 0.451] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 29 | 59 | 36 | 126 |
| CNN, mean pool | 30 | 58 | 42 | 120 |
