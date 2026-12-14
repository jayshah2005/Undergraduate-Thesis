# Disease CNN: CNN + ECA, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.484 [0.440, 0.532] | 0.308 [0.192, 0.462] | 0.504 [0.460, 0.554] | 0.067 [0.042, 0.095] | 0.110 [0.068, 0.157] |
| CNN + ECA, mean pool | 0.624 [0.588, 0.656] | 0.192 [0.192, 0.192] | 0.674 [0.634, 0.710] | 0.064 [0.057, 0.071] | 0.096 [0.088, 0.104] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 8 | 18 | 111 | 113 |
| CNN + ECA, mean pool | 5 | 21 | 73 | 151 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN + ECA, attention pool | 0.508 [0.464, 0.552] | 0.514 [0.462, 0.566] | 0.494 [0.416, 0.571] | 0.695 [0.654, 0.733] | 0.591 [0.544, 0.636] |
| CNN + ECA, mean pool | 0.508 [0.464, 0.548] | 0.526 [0.474, 0.578] | 0.468 [0.390, 0.545] | 0.689 [0.650, 0.727] | 0.597 [0.553, 0.637] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN + ECA, attention pool | 89 | 84 | 39 | 38 |
| CNN + ECA, mean pool | 91 | 82 | 41 | 36 |
