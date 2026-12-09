# Disease CNN: CNN, Vidal, 204 bands: every metric

## Leafroll, Vidal (26 + / 224 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.428 [0.388, 0.468] | 0.269 [0.154, 0.385] | 0.446 [0.406, 0.491] | 0.053 [0.031, 0.077] | 0.089 [0.051, 0.129] |
| CNN, mean pool | 0.512 [0.472, 0.552] | 0.346 [0.231, 0.423] | 0.531 [0.491, 0.571] | 0.079 [0.057, 0.100] | 0.129 [0.092, 0.162] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 7 | 19 | 124 | 100 |
| CNN, mean pool | 9 | 17 | 105 | 119 |

## Red blotch, Vidal (173 + / 77 −)

| model | accuracy [95% CI] | sensitivity [95% CI] | specificity [95% CI] | precision [95% CI] | F1 [95% CI] |
|---|---|---|---|---|---|
| CNN, attention pool | 0.468 [0.428, 0.508] | 0.468 [0.422, 0.514] | 0.468 [0.390, 0.532] | 0.664 [0.626, 0.699] | 0.549 [0.507, 0.589] |
| CNN, mean pool | 0.468 [0.432, 0.500] | 0.439 [0.399, 0.480] | 0.532 [0.468, 0.597] | 0.679 [0.643, 0.713] | 0.533 [0.495, 0.570] |

**Confusion counts** (P ≥ 0.5)

| model | true +, called + | true +, called − | true −, called + | true −, called − |
|---|---|---|---|---|
| CNN, attention pool | 81 | 92 | 41 | 36 |
| CNN, mean pool | 76 | 97 | 36 | 41 |
